import React, { useState } from 'react';

function App() {
  const [tasks, setTasks] = useState([]);
  const [loading, setLoading] = useState(false);

  const submitTask = async () => {
    setLoading(true);
    try {
      const res = await fetch('/api/tasks', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ action: 'process_image', payload: { image_url: 'http://example.com/img.jpg' } })
      });
      const data = await res.json();
      setTasks(prev => [...prev, { id: data.task_id, status: data.status }]);
    } catch (err) {
      console.error("Failed to submit task", err);
    } finally {
      setLoading(false);
    }
  };

  const checkStatus = async (taskId) => {
    try {
      const res = await fetch(`/api/tasks/${taskId}`);
      if (res.ok) {
        const data = await res.json();
        setTasks(prev => prev.map(t => t.id === taskId ? { ...t, status: data.status } : t));
      }
    } catch (err) {
      console.error("Failed to check status", err);
    }
  };

  return (
    <div style={{ maxWidth: '800px', margin: '0 auto', padding: '2rem' }}>
      <header style={{ marginBottom: '2rem', textAlign: 'center' }}>
        <h1 style={{ color: '#2c3e50', margin: '0 0 0.5rem 0' }}>TaskPulse</h1>
        <p style={{ color: '#7f8c8d', margin: 0 }}>Distributed Microservices Task Orchestrator</p>
      </header>

      <div style={{ display: 'flex', justifyContent: 'center', marginBottom: '2rem' }}>
        <button 
          onClick={submitTask} 
          disabled={loading}
          style={{
            padding: '10px 20px',
            fontSize: '16px',
            backgroundColor: '#3498db',
            color: 'white',
            border: 'none',
            borderRadius: '5px',
            cursor: loading ? 'not-allowed' : 'pointer',
            boxShadow: '0 2px 5px rgba(0,0,0,0.1)'
          }}
        >
          {loading ? 'Submitting...' : 'Submit New Task'}
        </button>
      </div>

      <div style={{ backgroundColor: 'white', borderRadius: '8px', padding: '1.5rem', boxShadow: '0 2px 10px rgba(0,0,0,0.05)' }}>
        <h2 style={{ marginTop: 0, color: '#34495e', borderBottom: '1px solid #eee', paddingBottom: '0.5rem' }}>Active Tasks</h2>
        
        {tasks.length === 0 ? (
          <p style={{ color: '#95a5a6', textAlign: 'center' }}>No tasks submitted yet.</p>
        ) : (
          <ul style={{ listStyle: 'none', padding: 0, margin: 0 }}>
            {tasks.map(task => (
              <li key={task.id} style={{ 
                display: 'flex', 
                justifyContent: 'space-between', 
                alignItems: 'center',
                padding: '1rem', 
                borderBottom: '1px solid #f1f2f6',
                backgroundColor: task.status === 'completed' ? '#f0fff4' : '#fffaf0'
              }}>
                <div>
                  <code style={{ backgroundColor: '#eee', padding: '2px 6px', borderRadius: '4px', fontSize: '14px' }}>
                    {task.id.split('-')[0]}...
                  </code>
                </div>
                
                <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
                  <span style={{ 
                    fontWeight: 'bold', 
                    color: task.status === 'completed' ? '#27ae60' : '#f39c12' 
                  }}>
                    {task.status === 'completed' ? 'Completed ✅' : 'Pending ⏳'}
                  </span>
                  
                  {task.status !== 'completed' && (
                    <button 
                      onClick={() => checkStatus(task.id)}
                      style={{
                        padding: '5px 10px',
                        fontSize: '12px',
                        backgroundColor: '#ecf0f1',
                        color: '#2c3e50',
                        border: '1px solid #bdc3c7',
                        borderRadius: '3px',
                        cursor: 'pointer'
                      }}
                    >
                      Refresh
                    </button>
                  )}
                </div>
              </li>
            ))}
          </ul>
        )}
      </div>
    </div>
  );
}

export default App;
