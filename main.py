from fastapi import FastAPI, Query, HTTPException
from data import menu
from model import MenuResponse

app = FastAPI(
    title = "chai point menu",
    description = "a simple api for chai point menu for kiosk and mobile",
)

@app.get("/")
def root():
    return {"message": "Hello welcome to chai point menu"}

# /menu is path
# category is query param
@app.get("/menu", response_model=MenuResponse)
def get_menu(category:str | None = Query(default=None)):
    result = {}
    if category:
        filtered_items = [item for item in menu if item["category"] == category]
        if len(filtered_items) == 0:
            raise HTTPException(status_code=404, detail="Category not found")
        result = {"items": filtered_items, "status": "success", "total": len(filtered_items)}
    else:
        result = {"items": menu, "status": "success", "total": len(menu)}
    return MenuResponse(**result)

@app.get("/menu/{id}", response_model=MenuResponse)
def get_menu_item(id: int):
    item = next((item for item in menu if item["id"] == id), None)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return MenuResponse(**{"items": [item], "status": "success", "total": 1})
