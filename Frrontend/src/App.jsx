
import { useEffect, useState } from "react";
import "./App.css";

function App() {
  const [students, setStudents] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const API_URL = import.meta.env.VITE_API_URL;

  useEffect(() => {
    fetch(`${API_URL}/db/`)
      .then((response) => {
        if (!response.ok) {
          throw new Error("Failed to fetch database records");
        }
        return response.json();
      })
      .then((result) => {
        setStudents(result.data);
        setLoading(false);
      })
      .catch((err) => {
        setError(err.message);
        setLoading(false);
      });
  }, []);

  return (
    <div className="container">
      <h1>PostgreSQL Database Records</h1>
      <p className="subtitle">
        Data fetched from Django REST API
      </p>

      {loading && <h3>Loading data...</h3>}

      {error && <p className="error">{error}</p>}

      {!loading && !error && (
        <>
          <div className="stats">
            Total Records: {students.length}
          </div>

          <table>
            <thead>
              <tr>
                <th>ID</th>
                <th>Name</th>
                <th>Email</th>
                <th>City</th>
              </tr>
            </thead>

            <tbody>
              {students.map((student) => (
                <tr key={student.id}>
                  <td>{student.id}</td>
                  <td>{student.name}</td>
                  <td>{student.email}</td>
                  <td>{student.city}</td>
                </tr>
              ))}
            </tbody>
          </table>

          {students.length === 0 && (
            <p>No records found in PostgreSQL.</p>
          )}
        </>
      )}
    </div>
  );
}

export default App;
