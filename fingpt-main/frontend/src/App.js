import React, { useState, useEffect, useRef } from "react";
import axios from "axios";
import Login from "./components/Login";
import "./styles.css";

/**
 * Simple Send icon (SVG) so we don't depend on icon packages.
 */
const SendIcon = ({ size = 18 }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
    <path d="M22 2L11 13" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"/>
    <path d="M22 2L15 22L11 13L2 9L22 2Z" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"/>
  </svg>
);

const API_URL = "http://127.0.0.1:8000";

function App() {
  const [isAuthenticated, setIsAuthenticated] = useState(false);
  const [user, setUser] = useState(null);
  const [query, setQuery] = useState("");
  const [messages, setMessages] = useState([]);
  const [logs, setLogs] = useState([]);
  const [loadingLogs, setLoadingLogs] = useState(true);
  const [isTyping, setIsTyping] = useState(false);
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef(null);

  useEffect(() => {
    // Check if user is already logged in
    const token = localStorage.getItem('authToken');
    const userPhone = localStorage.getItem('userPhone');
    if (token && userPhone) {
      setIsAuthenticated(true);
      setUser({ phone: userPhone });
    }
  }, []);

  useEffect(() => {
    if (isAuthenticated) {
      fetchLogs();
      // poll logs every 10s so sidebar stays fresh
      const id = setInterval(fetchLogs, 10000);
      return () => clearInterval(id);
    }
  }, [isAuthenticated]);

  useEffect(() => {
    // auto-scroll to bottom on new message
    if (messagesEndRef.current) {
      messagesEndRef.current.scrollIntoView({ behavior: "smooth" });
    }
  }, [messages]);

  async function fetchLogs() {
    setLoadingLogs(true);
    try {
      const res = await axios.get(`${API_URL}/admin/logs?limit=100`);
      setLogs(res.data);
    } catch (err) {
      console.error("Failed to fetch logs:", err);
    } finally {
      setLoadingLogs(false);
    }
  }

  const handleSend = async () => {
    if (!query.trim() || isLoading) return;
    const text = query.trim();
    setQuery("");
    setIsLoading(true);
    setIsTyping(true);
    
    const userMsg = { sender: "user", text, id: `u-${Date.now()}` };
    setMessages(prev => [...prev, userMsg]);

    try {
      const res = await axios.get(`${API_URL}/query`, { params: { text } });
      
      // Simulate typing delay for better UX
      setTimeout(() => {
        const aiMsg = {
          sender: "fingpt",
          text: res.data.response || res.data.error || "No response",
          agent: res.data.selected_agent || "Unknown",
          id: `a-${Date.now()}`
        };
        setMessages(prev => [...prev, aiMsg]);
        setIsTyping(false);
        setIsLoading(false);
        // refresh logs immediately so sidebar shows the latest
        fetchLogs();
      }, 1000);
    } catch (err) {
      console.error("API error:", err);
      setTimeout(() => {
        setMessages(prev => [...prev, { 
          sender: "fingpt", 
          text: "🚫 Backend not reachable. Please ensure the server is running.", 
          agent: "system",
          id: `e-${Date.now()}`
        }]);
        setIsTyping(false);
        setIsLoading(false);
      }, 1000);
    }
  };

  const handleKey = (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  const loadLogAsConversation = (log) => {
    // quick behaviour: when user clicks a log, push it into the chat area as one message
    setMessages(prev => [...prev, { 
      sender: "fingpt", 
      text: log.response || "(no response)", 
      agent: log.agent || "Unknown",
      id: `log-${Date.now()}`
    }]);
  };

  const handleLogin = (userData) => {
    setIsAuthenticated(true);
    setUser(userData);
  };

  const handleLogout = () => {
    localStorage.removeItem('authToken');
    localStorage.removeItem('userPhone');
    setIsAuthenticated(false);
    setUser(null);
    setMessages([]);
    setLogs([]);
  };

  if (!isAuthenticated) {
    return <Login onLogin={handleLogin} />;
  }

  return (
    <div className="app-root">
      <aside className="sidebar">
        <div className="sidebar-header">
          <h2>📜 Logs</h2>
          <button className="new-chat-btn" onClick={() => setMessages([])}>+ New Chat</button>
        </div>

        <div className="sidebar-list">
          {loadingLogs ? (
            <div className="small-muted">Loading logs…</div>
          ) : logs.length === 0 ? (
            <div className="small-muted">No logs yet</div>
          ) : (
            logs.map((log, index) => (
              <div key={log.id || index} className="log-item" onClick={() => loadLogAsConversation(log)}>
                <div className="log-query">{log.query || 'No query'}</div>
                <div className="log-meta">{log.agent || 'Unknown'} · {log.timestamp ? new Date(log.timestamp).toLocaleString() : 'No timestamp'}</div>
              </div>
            ))
          )}
        </div>
      </aside>

      <main className="main-panel">
        <header className="main-header">
          <div>
            <h1 className="brand">FinGPT</h1>
            <div className="subtitle">AI Financial Assistant</div>
          </div>
          <div className="user-menu">
            <span className="user-phone">📱 {user?.phone}</span>
            <button className="logout-btn" onClick={handleLogout}>Logout</button>
          </div>
        </header>

        <section className="messages-area" id="messages">
          {messages.length === 0 && (
            <div className="empty-state">
              <div className="welcome-icon">📊</div>
              <h3>Welcome to FinGPT</h3>
              <p className="muted">Your AI-powered financial assistant is ready to help</p>

            </div>
          )}

          {messages.map((m, i) => (
            <div key={m.id || i} className={`message-row ${m.sender === "user" ? "msg-user" : "msg-ai"}`}>
              <div className={`message-bubble ${m.sender === "user" ? "user-bubble" : "ai-bubble"}`}>
                {m.sender === "fingpt" && <div className="agent-tag">🤖 {m.agent}</div>}
                <div className="message-text">{m.text}</div>
              </div>
            </div>
          ))}

          {isTyping && (
            <div className="message-row msg-ai">
              <div className="message-bubble ai-bubble typing-indicator">
                <div className="agent-tag">🤖 FinGPT</div>
                <div className="typing-dots">
                  <span></span>
                  <span></span>
                  <span></span>
                </div>
              </div>
            </div>
          )}

          <div ref={messagesEndRef} />
        </section>

        <footer className="input-bar">
          <textarea
            className={`input-textarea ${isLoading ? 'loading' : ''}`}
            placeholder={isLoading ? "FinGPT is thinking..." : "Ask about stocks, market analysis, financial reports..."}
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            onKeyDown={handleKey}
            rows={1}
            disabled={isLoading}
          />
          <button 
            className={`send-btn ${isLoading ? 'loading' : ''}`} 
            onClick={handleSend} 
            title="Send"
            disabled={isLoading || !query.trim()}
          >
            {isLoading ? (
              <div className="spinner"></div>
            ) : (
              <SendIcon />
            )}
          </button>
        </footer>
      </main>
    </div>
  );
}

export default App;
