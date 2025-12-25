from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr
from typing import List
import uuid
from datetime import datetime

app = FastAPI(title="Enterprise API Testing Demo")

# In-memory storage
customers_db = {}
orders_db = {}
auth_tokens = {}

# --- MODELS ---
class CustomerCreate(BaseModel):
    email: EmailStr
    firstName: str
    lastName: str

class Customer(CustomerCreate):
    customerId: str
    status: str = "ACTIVE"
    kycStatus: str = "PENDING"
    createdAt: str

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class OrderCreate(BaseModel):
    customerId: str
    items: List[dict]

class Order(BaseModel):
    orderId: str
    customerId: str
    orderNumber: str
    totalAmount: float
    status: str = "PENDING"
    createdAt: str

# --- ENDPOINTS ---
@app.get("/health")
def health():
    return {"status": "healthy", "timestamp": datetime.utcnow().isoformat()}

@app.post("/auth/login")
def login(data: LoginRequest):
    if data.email == "test@example.com" and data.password == "ValidPass123!":
        token = str(uuid.uuid4())
        auth_tokens[token] = data.email
        return {"accessToken": token, "expiresIn": 3600}
    raise HTTPException(status_code=401, detail="Invalid credentials")

@app.post("/customers", status_code=201)
def create_customer(customer: CustomerCreate):
    if any(c["email"] == customer.email for c in customers_db.values()):
        raise HTTPException(status_code=409, detail="Email already exists")
    
    cust_id = str(uuid.uuid4())
    new_customer = Customer(
        customerId=cust_id,
        email=customer.email,
        firstName=customer.firstName,
        lastName=customer.lastName,
        createdAt=datetime.utcnow().isoformat()
    )
    customers_db[cust_id] = new_customer.dict()
    return new_customer

@app.get("/customers/{customer_id}")
def get_customer(customer_id: str):
    if customer_id not in customers_db:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customers_db[customer_id]

@app.patch("/customers/{customer_id}/kyc")
def update_kyc(customer_id: str, kyc_status: dict):
    if customer_id not in customers_db:
        raise HTTPException(status_code=404, detail="Customer not found")
    customers_db[customer_id]["kycStatus"] = kyc_status.get("kycStatus")
    return customers_db[customer_id]

@app.post("/orders", status_code=201)
def create_order(order: OrderCreate):
    if order.customerId not in customers_db:
        raise HTTPException(status_code=404, detail="Customer not found")
    
    customer = customers_db[order.customerId]
    if customer["kycStatus"] != "VERIFIED":
        raise HTTPException(status_code=403, detail="KYC verification required")
    
    order_id = str(uuid.uuid4())
    total = sum(item["quantity"] * item["unitPrice"] for item in order.items)
    
    new_order = Order(
        orderId=order_id,
        customerId=order.customerId,
        orderNumber=f"ORD-{datetime.now().strftime('%Y%m%d')}-{len(orders_db)+1:04d}",
        totalAmount=total,
        createdAt=datetime.utcnow().isoformat()
    )
    orders_db[order_id] = new_order.dict()
    return new_order

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
