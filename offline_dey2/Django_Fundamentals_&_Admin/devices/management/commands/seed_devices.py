from django.core.management.base import BaseCommand

from devices.models import Device


DEVICES = (
	('NP-CH-R01', 'Chennai Core Router', Device.DeviceType.ROUTER, '10.10.1.1', Device.Status.ONLINE, 'Chennai'),
	('NP-CH-S01', 'Chennai Access Switch', Device.DeviceType.SWITCH, '10.10.1.2', Device.Status.OFFLINE, 'Chennai'),
	('NP-CH-SV01', 'Chennai Application Server', Device.DeviceType.SERVER, '10.10.1.3', Device.Status.ONLINE, 'Chennai'),
	('NP-BL-R01', 'Bengaluru Edge Router', Device.DeviceType.ROUTER, '10.20.1.1', Device.Status.OFFLINE, 'Bengaluru'),
	('NP-BL-S01', 'Bengaluru Distribution Switch', Device.DeviceType.SWITCH, '10.20.1.2', Device.Status.ONLINE, 'Bengaluru'),
	('NP-BL-SV01', 'Bengaluru Database Server', Device.DeviceType.SERVER, '10.20.1.3', Device.Status.ONLINE, 'Bengaluru'),
	('NP-HY-R01', 'Hyderabad Core Router', Device.DeviceType.ROUTER, '10.30.1.1', Device.Status.ONLINE, 'Hyderabad'),
	('NP-HY-S01', 'Hyderabad Access Switch', Device.DeviceType.SWITCH, '10.30.1.2', Device.Status.ONLINE, 'Hyderabad'),
	('NP-HY-SV01', 'Hyderabad Backup Server', Device.DeviceType.SERVER, '10.30.1.3', Device.Status.OFFLINE, 'Hyderabad'),
	('NP-CB-R01', 'Coimbatore Branch Router', Device.DeviceType.ROUTER, '10.40.1.1', Device.Status.ONLINE, 'Coimbatore'),
	('NP-CB-S01', 'Coimbatore Access Switch', Device.DeviceType.SWITCH, '10.40.1.2', Device.Status.ONLINE, 'Coimbatore'),
	('NP-CB-SV01', 'Coimbatore File Server', Device.DeviceType.SERVER, '10.40.1.3', Device.Status.ONLINE, 'Coimbatore'),
	('NP-MU-R01', 'Mumbai Core Router', Device.DeviceType.ROUTER, '10.50.1.1', Device.Status.ONLINE, 'Mumbai'),
	('NP-MU-S01', 'Mumbai Distribution Switch', Device.DeviceType.SWITCH, '10.50.1.2', Device.Status.OFFLINE, 'Mumbai'),
	('NP-MU-SV01', 'Mumbai Monitoring Server', Device.DeviceType.SERVER, '10.50.1.3', Device.Status.ONLINE, 'Mumbai'),
)


class Command(BaseCommand):
	help = 'Create predefined network devices without changing existing records.'

	def handle(self, *args, **options):
		created_count = 0
		for device_id, name, device_type, ip_address, status, location in DEVICES:
			_, created = Device.objects.get_or_create(
				device_id=device_id,
				defaults={
					'device_name': name,
					'device_type': device_type,
					'ip_address': ip_address,
					'status': status,
					'location': location,
				},
			)
			created_count += int(created)
		self.stdout.write(f'Created: {created_count}; existing: {len(DEVICES) - created_count}; current total: {Device.objects.count()}')