import { Link } from 'react-router-dom'

function Home() {
  return (
   <div>
     <h1>Welcome to the Home Page</h1>
     <nav>
        <Link to="/">Home</Link> |{' '}
        <Link to="/about">About</Link> |{' '}
        <Link to="/employees">Employees</Link>
      </nav>
   </div>
  );
}

export default Home;