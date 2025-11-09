"""Authentication routes for FinGPT backend."""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import random
import time

router = APIRouter(prefix="/auth", tags=["auth"])

# Store OTPs temporarily (in production, use Redis or database)
otp_store = {}

class OTPRequest(BaseModel):
    phone: str

@router.post("/send-otp")
def send_otp(request: OTPRequest):
    """Send OTP to phone number."""
    # Generate random 6-digit OTP
    otp = str(random.randint(100000, 999999))
    
    # Store OTP with timestamp
    otp_store[request.phone] = {
        "otp": otp,
        "timestamp": time.time()
    }
    
    print(f"\n🔐 NEW OTP for {request.phone}: {otp}")
    print(f"📱 SMS would be sent to: +91{request.phone}")
    print(f"💬 Message: Your FinGPT OTP is {otp}. Valid for 5 minutes.\n")
    return {"success": True, "message": "OTP sent successfully", "otp": otp}

class OTPVerifyRequest(BaseModel):
    phone: str
    otp: str

@router.post("/verify-otp")
def verify_otp(request: OTPVerifyRequest):
    """Verify OTP and login."""
    print(f"\n✅ OTP Verification attempt for {request.phone}: {request.otp}")
    
    # Check if OTP exists for this phone
    if request.phone not in otp_store:
        print(f"❌ No OTP found for {request.phone}\n")
        return {"success": False, "message": "No OTP sent for this number"}
    
    stored_data = otp_store[request.phone]
    stored_otp = stored_data["otp"]
    
    # Check if OTP is expired (5 minutes)
    if time.time() - stored_data["timestamp"] > 300:
        print(f"❌ OTP expired for {request.phone}\n")
        del otp_store[request.phone]
        return {"success": False, "message": "OTP expired. Please request a new one."}
    
    if request.otp == stored_otp:
        print(f"✅ OTP verified successfully for {request.phone}\n")
        del otp_store[request.phone]  # Remove used OTP
        return {"success": True, "token": "mock_token", "user": {"phone": request.phone}}
    else:
        print(f"❌ Invalid OTP for {request.phone}\n")
        return {"success": False, "message": "Invalid OTP"}

@router.get("/get-otp/{phone}")
def get_otp(phone: str):
    """Get OTP for testing purposes."""
    if phone in otp_store:
        otp = otp_store[phone]["otp"]
        print(f"\n🔍 OTP requested for testing: {phone} -> {otp}\n")
        return {"otp": otp}
    else:
        print(f"\n❌ No OTP found for {phone}\n")
        return {"otp": None}

@router.post("/login")
def login():
    """User login endpoint."""
    return {"message": "Login successful", "token": "mock_token"}