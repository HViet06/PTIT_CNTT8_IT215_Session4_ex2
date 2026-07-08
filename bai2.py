"""
Endpoint hiện tại có Path Parameter. Path Parameter được khai báo trong route:
@app.get('/orders/status/{status}')
Path Parameter trong bài này là biến status
Khi gọi:
GET /orders/status/pending
thì biến status sẽ nhận giá trị 'pending'
Mặc dù API nhận được giá trị từ URL nhưng lại không sử dụng giá trị này trong quá trình xử lý dữ liệu. 
Hàm chỉ trả về toàn bộ danh sách orders nên kết quả luôn chứa tất cả các đơn hàng, bao gồm pending, paid và cancelled.
Dòng code khiến API bỏ qua giá trị status là: return orders
Do không có bước lọc dữ liệu theo trạng thái nên API trả về sai nghiệp vụ. Cần sử dụng giá trị của biến status để lọc những đơn hàng có trường 'status' trùng với giá trị được truyền trên URL trước khi trả về kết quả
"""
from fastapi import FastAPI
app = FastAPI()
orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]
@app.get("/orders/status/{status}")
def get_orders_by_status(status: str):
    valid_status = ["pending", "paid", "cancelled"]
    if status not in valid_status:
        return {"message": "Trạng thái đơn hàng không hợp lệ"}
    result = []
    for order in orders:
        if order["status"] == status:
            result.append(order)
    return result