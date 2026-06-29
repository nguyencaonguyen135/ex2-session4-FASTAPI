from fastapi import FastAPI, HTTPException

app = FastAPI()

orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]

# Danh sách các trạng thái hợp lệ theo nghiệp vụ
VALID_STATUSES = ["pending", "paid", "cancelled"]

@app.get("/orders/status/{status}")
def get_orders_by_status(status: str):
    # Bước 1: Kiểm tra trạng thái hợp lệ
    if status not in VALID_STATUSES:
        raise HTTPException(status_code=400, detail="Trạng thái đơn hàng không hợp lệ")
        
    # Bước 2: Lọc các đơn hàng có status trùng với Path Parameter
    filtered_orders = [order for order in orders if order["status"] == status]
    
    # Bước 3: Trả về kết quả đã lọc
    return filtered_orders