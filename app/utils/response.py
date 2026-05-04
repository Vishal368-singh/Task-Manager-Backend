from typing import Any, Optional, Dict
from pydantic import BaseModel


class SuccessResponse(BaseModel):
    success: bool = True
    data: Any
    
    class Config:
        from_attributes = True


class ErrorResponse(BaseModel):
    success: bool = False
    error: str
    message: str


class PaginatedResponse(BaseModel):
    success: bool = True
    data: Dict
    
    class Config:
        from_attributes = True


def success_response(data: Any):
    """Create a success response"""
    return {"success": True, "data": data}


def error_response(error: str, message: str):
    """Create an error response"""
    return {"success": False, "error": error, "message": message}


def paginated_response(items: list, total: int, page: int, page_size: int):
    """Create a paginated response"""
    total_pages = (total + page_size - 1) // page_size
    return {
        "success": True,
        "data": {
            "items": items,
            "total": total,
            "page": page,
            "pageSize": page_size,
            "totalPages": total_pages
        }
    }
