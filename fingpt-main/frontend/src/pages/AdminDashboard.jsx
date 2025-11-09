import React, { useEffect, useState } from "react";
import axios from "axios";

const AdminDashboard = () => {
  const [logs, setLogs] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchLogs = async () => {
      try {
        const response = await axios.get("http://127.0.0.1:8000/admin/logs");
        setLogs(response.data);
      } catch (error) {
        console.error("Error fetching logs:", error);
      } finally {
        setLoading(false);
      }
    };
    fetchLogs();
  }, []);

  return (
    <div className="max-w-6xl mx-auto mt-10 bg-white shadow-lg rounded-2xl p-6">
      <h2 className="text-2xl font-bold text-center mb-4">🧠 FinGPT Admin Dashboard</h2>

      {loading ? (
        <p className="text-center text-gray-500">Loading logs...</p>
      ) : (
        <table className="min-w-full table-auto border-collapse">
          <thead>
            <tr className="bg-gray-100 text-gray-700">
              <th className="p-3 border">ID</th>
              <th className="p-3 border">User</th>
              <th className="p-3 border">Agent</th>
              <th className="p-3 border">Query</th>
              <th className="p-3 border">Response</th>
              <th className="p-3 border">Timestamp</th>
            </tr>
          </thead>
          <tbody>
            {logs.map((log) => (
              <tr key={log.id} className="hover:bg-gray-50">
                <td className="border p-2 text-sm">{log.id}</td>
                <td className="border p-2 text-sm">{log.user}</td>
                <td className="border p-2 text-sm font-medium">{log.agent}</td>
                <td className="border p-2 text-sm">{log.query}</td>
                <td className="border p-2 text-sm">{log.response}</td>
                <td className="border p-2 text-sm">{new Date(log.timestamp).toLocaleString()}</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  );
};

export default AdminDashboard;
