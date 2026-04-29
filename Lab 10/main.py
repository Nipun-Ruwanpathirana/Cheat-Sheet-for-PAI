import hashlib
import hmac
import secrets
import time
import jwt
import datetime

# --- Global Configurations & Mock Databases ---
JWT_SECRET = "super_secret_jwt_key_2026"
DEVICE_SHARED_SECRET = b"super_secret_device_key_2026"
PBKDF2_ITERATIONS = 200000

# Mock databases to simulate server storage
db_users = {}           # Stores {username: {"salt": bytes, "password_hash": bytes}}
db_reset_tokens = {}    # Stores {username: {"token": str, "exp": float}}

# --- 1. User Registration & Login (Task 2 & 5) ---
def register_patient(username, password):
    print(f"\n--- Registering Patient: {username} ---")
    salt = secrets.token_bytes(16)
    password_hash = hashlib.pbkdf2_hmac('sha256', password.encode(), salt, PBKDF2_ITERATIONS)
    
    db_users[username] = {
        "salt": salt,
        "password_hash": password_hash
    }
    print("Patient registered securely using PBKDF2.")

def login_patient(username, password):
    print(f"\n--- Patient Login: {username} ---")
    if username not in db_users:
        print("Login Failed: User not found.")
        return None
    
    user_record = db_users[username]
    salt = user_record["salt"]
    stored_hash = user_record["password_hash"]
    
    # Re-hash the provided password with the stored salt
    check_hash = hashlib.pbkdf2_hmac('sha256', password.encode(), salt, PBKDF2_ITERATIONS)
    
    if hmac.compare_digest(stored_hash, check_hash):
        print("Login Successful! Generating JWT...")
        # Issue JWT (Task 5)
        payload = {
            "user_id": username,
            "role": "patient",
            "exp": datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=1),
            "iat": datetime.datetime.now(datetime.timezone.utc)
        }
        token = jwt.encode(payload, JWT_SECRET, algorithm="HS256")
        print(f"Session Token Issued: {token[:30]}...")
        return token
    else:
        print("Login Failed: Incorrect password.")
        return None

def verify_session(token):
    try:
        decoded = jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
        print(f"Session Verified for user: {decoded['user_id']}")
        return True
    except jwt.ExpiredSignatureError:
        print("Session Error: Token has expired.")
        return False
    except jwt.InvalidTokenError:
        print("Session Error: Invalid token.")
        return False

# --- 2. Wearable Device Communication (Task 1 & 3) ---
def simulate_wearable_transmission(patient_id, hr, bp, temp):
    print("\n--- Wearable Device Transmitting Data ---")
    # Formulate the payload
    data_payload = f"PatientID={patient_id};HR={hr};BP={bp};Temp={temp}"
    
    # Task 1: Hash the data for integrity
    data_hash = hashlib.sha256(data_payload.encode('utf-8')).hexdigest()
    
    # Task 3: Sign the transmission using HMAC for device authentication
    # We sign the combination of data and its hash
    message_to_sign = f"{data_payload}|{data_hash}"
    signature = hmac.new(DEVICE_SHARED_SECRET, message_to_sign.encode(), hashlib.sha256).hexdigest()
    
    print(f"Sending Payload: {data_payload}")
    return data_payload, data_hash, signature

def receive_cloud_data(payload, received_hash, signature):
    print("\n--- Cloud Server Receiving Data ---")
    
    # 1. Device Authentication (HMAC verification)
    expected_message = f"{payload}|{received_hash}"
    expected_signature = hmac.new(DEVICE_SHARED_SECRET, expected_message.encode(), hashlib.sha256).hexdigest()
    
    if not hmac.compare_digest(signature, expected_signature):
        print("ALERT: Device authentication failed! Rejecting payload.")
        return
    print("Device Authenticated.")
    
    # 2. Data Integrity Check (Hash verification)
    calculated_hash = hashlib.sha256(payload.encode('utf-8')).hexdigest()
    if not hmac.compare_digest(received_hash, calculated_hash):
        print("ALERT: Data tampering detected in transit!")
        return
    print("Data Integrity Verified. Vitals safely recorded.")

# --- 3. Password Reset (Task 4) ---
def request_password_reset(username):
    print(f"\n--- Requesting Password Reset for {username} ---")
    if username in db_reset_tokens:
        print("Invalidating previous reset token...")
        del db_reset_tokens[username]
        
    token = secrets.token_urlsafe(32)
    db_reset_tokens[username] = {
        "token": token,
        "exp": time.time() + 3600 # Valid for 1 hour
    }
    
    reset_link = f"https://ehealth.ai/reset/{token}"
    print(f"Secure Reset Link Generated: {reset_link}")


# --- Main Pipeline Simulation ---
def main():
    print("Initializing Smart E-Health Security Pipeline...")
    
    # Step 1: Register and Login (PBKDF2 & JWT)
    patient_username = "Patient102"
    patient_password = "SecurePassword123!"
    
    register_patient(patient_username, patient_password)
    session_token = login_patient(patient_username, patient_password)
    
    # Verify the JWT session
    if session_token:
        verify_session(session_token)
        
    # Step 2: Wearable transmits data (Hashing & HMAC)
    payload, data_hash, signature = simulate_wearable_transmission("102", 88, "120/80", 37.2)
    
    # Step 3: Cloud processes valid data
    receive_cloud_data(payload, data_hash, signature)
    
    # Step 4: Simulate Man-in-the-Middle Attack (Tampering)
    print("\n--- Simulating MITM Attack ---")
    tampered_payload = "PatientID=102;HR=60;BP=120/80;Temp=37.2"
    receive_cloud_data(tampered_payload, data_hash, signature) # Sending altered payload with old hash/signature
    
    # Step 5: Password Reset (Token Generation)
    request_password_reset(patient_username)
    request_password_reset(patient_username) # Second request to show invalidation

if __name__ == "__main__":
    main()