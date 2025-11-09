import React, { useState } from 'react';
import axios from 'axios';

const API_URL = "http://127.0.0.1:8000";

const Login = ({ onLogin }) => {
  const [step, setStep] = useState('phone'); // 'phone' or 'otp'
  const [phoneNumber, setPhoneNumber] = useState('');
  const [otp, setOtp] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState('');
  const [successMessage, setSuccessMessage] = useState('');

  const handleSendOTP = async (e) => {
    e.preventDefault();
    if (!phoneNumber.trim() || phoneNumber.length !== 10) {
      setError('Please enter a valid 10-digit phone number');
      return;
    }

    setIsLoading(true);
    setError('');

    try {
      const response = await axios.post(`${API_URL}/auth/send-otp`, {
        phone: phoneNumber
      });
      
      if (response.data.success) {
        setStep('otp');
        setError('');
        setSuccessMessage('OTP sent successfully!');
        
        // Auto-fetch OTP for testing (remove in production)
        setTimeout(async () => {
          try {
            const otpResponse = await axios.get(`${API_URL}/auth/get-otp/${phoneNumber}`);
            if (otpResponse.data.otp) {
              setOtp(otpResponse.data.otp);
              setSuccessMessage(`OTP: ${otpResponse.data.otp} (auto-filled for testing)`);
            }
          } catch (err) {
            console.log('Could not auto-fetch OTP');
          }
        }, 1000);
        
        setTimeout(() => setSuccessMessage(''), 8000);
      } else {
        setError(response.data.message || 'Failed to send OTP');
      }
    } catch (err) {
      console.error('OTP send error:', err);
      if (err.response?.data?.detail) {
        const detail = err.response.data.detail;
        setError(typeof detail === 'string' ? detail : JSON.stringify(detail));
      } else {
        setError('Failed to send OTP. Please check your connection and try again.');
      }
    } finally {
      setIsLoading(false);
    }
  };

  const handleVerifyOTP = async (e) => {
    e.preventDefault();
    if (!otp.trim() || otp.length !== 6) {
      setError('Please enter the complete 6-digit OTP');
      return;
    }

    setIsLoading(true);
    setError('');

    try {
      const response = await axios.post(`${API_URL}/auth/verify-otp`, {
        phone: phoneNumber,
        otp: otp
      });
      
      if (response.data.success) {
        localStorage.setItem('authToken', response.data.token);
        localStorage.setItem('userPhone', phoneNumber);
        onLogin(response.data.user);
      } else {
        setError(response.data.message || 'Invalid OTP');
        setOtp(''); // Clear OTP field on error
      }
    } catch (err) {
      console.error('OTP verify error:', err);
      if (err.response?.data?.detail) {
        const detail = err.response.data.detail;
        setError(typeof detail === 'string' ? detail : JSON.stringify(detail));
      } else {
        setError('Invalid OTP. Please try again.');
      }
      setOtp(''); // Clear OTP field on error
    } finally {
      setIsLoading(false);
    }
  };

  const handleResendOTP = async () => {
    setIsLoading(true);
    setError('');
    setOtp(''); // Clear current OTP

    try {
      const response = await axios.post(`${API_URL}/auth/send-otp`, {
        phone: phoneNumber
      });
      
      if (response.data.success) {
        setSuccessMessage('New OTP sent successfully!');
        setTimeout(() => setSuccessMessage(''), 3000);
      } else {
        setError(response.data.message || 'Failed to resend OTP');
      }
    } catch (err) {
      console.error('Resend OTP error:', err);
      if (err.response?.data?.detail) {
        const detail = err.response.data.detail;
        setError(typeof detail === 'string' ? detail : JSON.stringify(detail));
      } else {
        setError('Failed to resend OTP. Please try again.');
      }
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="login-container">
      <div className="login-card">
        <div className="login-header">
          <div className="login-icon">📱</div>
          <h1 className="login-title">Welcome to FinGPT</h1>
          <p className="login-subtitle">
            {step === 'phone' 
              ? 'Enter your phone number to get started' 
              : 'Enter the OTP sent to your phone'
            }
          </p>
        </div>

        {step === 'phone' ? (
          <form onSubmit={handleSendOTP} className="login-form">
            <div className="input-group">
              <label htmlFor="phone" className="input-label">Phone Number</label>
              <div className="phone-input-container">
                <span className="country-code">+91</span>
                <input
                  id="phone"
                  type="tel"
                  className="phone-input"
                  placeholder="Enter your phone number"
                  value={phoneNumber}
                  onChange={(e) => setPhoneNumber(e.target.value.replace(/\D/g, '').slice(0, 10))}
                  disabled={isLoading}
                />
              </div>
            </div>

            {error && <div className="error-message">{error}</div>}
            {successMessage && <div className="success-message">{successMessage}</div>}

            <button 
              type="submit" 
              className="login-btn"
              disabled={isLoading || phoneNumber.length !== 10}
            >
              {isLoading ? (
                <div className="btn-spinner"></div>
              ) : (
                'Send OTP'
              )}
            </button>
          </form>
        ) : (
          <form onSubmit={handleVerifyOTP} className="login-form">
            <div className="input-group">
              <label htmlFor="otp" className="input-label">
                OTP sent to +91 {phoneNumber}
              </label>
              <input
                id="otp"
                type="text"
                className="otp-input"
                placeholder="Enter 6-digit OTP"
                value={otp}
                onChange={(e) => setOtp(e.target.value.replace(/\D/g, '').slice(0, 6))}
                disabled={isLoading}
                maxLength={6}
              />
            </div>

            {error && <div className="error-message">{error}</div>}
            {successMessage && <div className="success-message">{successMessage}</div>}

            <button 
              type="submit" 
              className="login-btn"
              disabled={isLoading || otp.length !== 6}
            >
              {isLoading ? (
                <div className="btn-spinner"></div>
              ) : (
                'Verify & Login'
              )}
            </button>

            <div className="login-actions">
              <button 
                type="button" 
                className="link-btn"
                onClick={() => {
                  setStep('phone');
                  setOtp('');
                  setError('');
                }}
                disabled={isLoading}
              >
                ← Change Phone Number
              </button>
              <button 
                type="button" 
                className="link-btn resend-btn"
                onClick={handleResendOTP}
                disabled={isLoading}
              >
                🔄 Resend OTP
              </button>
            </div>
          </form>
        )}

        <div className="login-footer">
          <p className="footer-text">
            By continuing, you agree to our Terms of Service and Privacy Policy
          </p>
        </div>
      </div>
    </div>
  );
};

export default Login;