from io import StringIO
from ipaddress import ip_address

from django.contrib import admin
from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.db import IntegrityError, transaction
from django.test import TestCase
from django.urls import reverse
from django.utils.dateformat import format as format_date

from .admin import DeviceAdmin
from .models import Device


class DeviceModelTests(TestCase):
	def setUp(self):
		self.device = Device.objects.create(
			device_id='RTR-001',
			device_name='Main Router',
			device_type=Device.DeviceType.ROUTER,
			ip_address='192.0.2.1',
			location='Main Office',
		)

	def test_default_status_and_created_at(self):
		self.assertEqual(self.device.status, Device.Status.ONLINE)
		self.assertIsNotNone(self.device.created_at)

	def test_device_id_is_unique(self):
		with self.assertRaises(IntegrityError), transaction.atomic():
			Device.objects.create(
				device_id=self.device.device_id,
				device_name='Duplicate',
				device_type=Device.DeviceType.SWITCH,
				ip_address='192.0.2.2',
				location='Main Office',
			)

	def test_string_representation(self):
		self.assertEqual(str(self.device), 'RTR-001 - Main Router')


class DeviceAdminTests(TestCase):
	def test_device_admin_registration_and_configuration(self):
		device_admin = admin.site._registry[Device]
		self.assertIsInstance(device_admin, DeviceAdmin)
		self.assertEqual(device_admin.list_display, (
			'device_id', 'device_name', 'device_type', 'ip_address', 'status', 'location',
		))
		self.assertEqual(device_admin.search_fields, ('device_id', 'device_name', 'ip_address'))
		self.assertEqual(device_admin.list_filter, ('device_type', 'status'))
		self.assertEqual(device_admin.ordering, ('device_id',))

	def test_admin_index_shows_device_add_and_change_links(self):
		user = get_user_model().objects.create_superuser(username='admin-test')
		self.client.force_login(user)

		response = self.client.get(reverse('admin:index'))

		self.assertContains(response, reverse('admin:devices_device_add'))
		self.assertContains(response, reverse('admin:devices_device_changelist'))
		self.assertEqual(self.client.get(reverse('admin:devices_device_add')).status_code, 200)
		self.assertEqual(self.client.get(reverse('admin:devices_device_changelist')).status_code, 200)


class DeviceFrontendTests(TestCase):
	def setUp(self):
		self.router = Device.objects.create(
			device_id='RTR-001', device_name='Core Router', device_type=Device.DeviceType.ROUTER,
			ip_address='192.0.2.1', location='London',
		)
		self.switch = Device.objects.create(
			device_id='SWT-002', device_name='Edge Switch', device_type=Device.DeviceType.SWITCH,
			ip_address='192.0.2.2', status=Device.Status.OFFLINE, location='London',
		)
		self.server = Device.objects.create(
			device_id='SRV-003', device_name='Application Server', device_type=Device.DeviceType.SERVER,
			ip_address='2001:db8::1', location='Paris',
		)

	def test_dashboard_counts_and_add_link(self):
		response = self.client.get(reverse('devices:dashboard'))
		self.assertEqual(response.status_code, 200)
		self.assertEqual(response.context['counts'], {'total': 3, 'online': 2, 'offline': 1, 'locations': 2})
		self.assertContains(response, reverse('admin:devices_device_add'))

	def test_inventory_displays_device_fields(self):
		response = self.client.get(reverse('devices:device_list'))
		for value in ('RTR-001', 'Core Router', 'Router', '192.0.2.1', 'Online', 'London',
					  format_date(self.router.created_at, 'M j, Y')):
			self.assertContains(response, value)
		self.assertContains(response, reverse('admin:devices_device_add'))

	def test_search_matches_name_id_ip_and_location(self):
		for term in ('core', 'rtr-001', '192.0.2.1', 'london'):
			with self.subTest(term=term):
				response = self.client.get(reverse('devices:device_list'), {'q': term})
				self.assertContains(response, 'Core Router')
				self.assertNotContains(response, 'Application Server')
				self.assertEqual(response.context['search'], term)

	def test_combined_filters_and_clear_link(self):
		response = self.client.get(reverse('devices:device_list'), {
			'q': 'london', 'device_type': 'Switch', 'status': 'Offline',
		})
		self.assertContains(response, 'Edge Switch')
		self.assertNotContains(response, 'Core Router')
		self.assertNotContains(response, 'Application Server')
		self.assertEqual(response.context['selected_type'], 'Switch')
		self.assertEqual(response.context['selected_status'], 'Offline')
		self.assertContains(response, 'href="/devices/"')
		self.assertEqual(Device.objects.count(), 3)

	def test_invalid_filters_are_ignored_and_search_is_escaped(self):
		response = self.client.get(reverse('devices:device_list'), {
			'device_type': 'invalid', 'status': 'invalid', 'q': '<script>',
		})
		self.assertEqual(response.context['selected_type'], '')
		self.assertEqual(response.context['selected_status'], '')
		self.assertContains(response, '&lt;script&gt;')
		self.assertNotContains(response, '<script>')

	def test_empty_states_and_zero_counts(self):
		Device.objects.all().delete()
		dashboard = self.client.get(reverse('devices:dashboard'))
		self.assertEqual(dashboard.context['counts'], {'total': 0, 'online': 0, 'offline': 0, 'locations': 0})
		self.assertContains(dashboard, 'No devices yet')
		inventory = self.client.get(reverse('devices:device_list'))
		self.assertContains(inventory, 'Your device inventory is empty.')
		filtered = self.client.get(reverse('devices:device_list'), {'q': 'missing'})
		self.assertContains(filtered, 'Try adjusting or clearing your filters.')


class SeedDevicesTests(TestCase):
	def run_seed(self):
		output = StringIO()
		call_command('seed_devices', stdout=output)
		return output.getvalue()

	def test_seed_counts_and_idempotency(self):
		self.assertIn('Created: 15; existing: 0; current total: 15', self.run_seed())
		self.assertEqual(Device.objects.count(), 15)
		for device_type in Device.DeviceType.values:
			self.assertEqual(Device.objects.filter(device_type=device_type).count(), 5)
		self.assertEqual(Device.objects.filter(status=Device.Status.ONLINE).count(), 11)
		self.assertEqual(Device.objects.filter(status=Device.Status.OFFLINE).count(), 4)
		self.assertEqual(set(Device.objects.values_list('location', flat=True)), {
			'Chennai', 'Bengaluru', 'Hyderabad', 'Coimbatore', 'Mumbai',
		})
		self.assertTrue(all(ip_address(device.ip_address).is_private for device in Device.objects.all()))
		self.assertIn('Created: 0; existing: 15; current total: 15', self.run_seed())
		self.assertEqual(Device.objects.count(), 15)

	def test_existing_records_are_not_overwritten(self):
		original = Device.objects.create(
			device_id='NP-CH-R01', device_name='Learner Router', device_type=Device.DeviceType.SERVER,
			ip_address='192.168.10.5', status=Device.Status.OFFLINE, location='Learner Site',
		)
		learner = Device.objects.create(
			device_id='LEARNER-1', device_name='Learner Switch', device_type=Device.DeviceType.SWITCH,
			ip_address='192.168.10.6', location='Learner Site',
		)
		before = Device.objects.values().get(pk=original.pk)
		self.assertIn('Created: 14; existing: 1; current total: 16', self.run_seed())
		self.assertEqual(Device.objects.values().get(pk=original.pk), before)
		self.assertTrue(Device.objects.filter(pk=learner.pk, device_name='Learner Switch').exists())
		self.assertIn('Created: 0; existing: 15; current total: 16', self.run_seed())
		self.assertEqual(Device.objects.values().get(pk=original.pk), before)

	def test_seeded_dashboard_inventory_and_admin_filters(self):
		self.run_seed()
		dashboard = self.client.get(reverse('devices:dashboard'))
		self.assertEqual(dashboard.context['counts'], {'total': 15, 'online': 11, 'offline': 4, 'locations': 5})
		inventory = self.client.get(reverse('devices:device_list'), {
			'q': 'Chennai', 'device_type': 'Switch', 'status': 'Offline',
		})
		self.assertContains(inventory, 'Chennai Access Switch')
		self.assertNotContains(inventory, 'Chennai Core Router')
		self.assertContains(inventory, reverse('admin:devices_device_add'))

		user = get_user_model().objects.create_superuser(username='seed-admin-test')
		self.client.force_login(user)
		admin_list = self.client.get(reverse('admin:devices_device_changelist'), {
			'q': 'Chennai', 'device_type__exact': 'Switch', 'status__exact': 'Offline',
		})
		self.assertEqual(admin_list.status_code, 200)
		self.assertContains(admin_list, 'Chennai Access Switch')
		self.assertNotContains(admin_list, 'Chennai Core Router')
		self.assertEqual(self.client.get(reverse('admin:devices_device_add')).status_code, 200)
