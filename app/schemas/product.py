




from pydantic import BaseModel, Field

#Request DTO
class  ProductCreate(BaseModel):
    name: str = Field(min_length=2)
    description: str |None = None 
    price: float = Field(gt=0)
    quantity: int = Field(ge=0)

#Update DTO
class ProductUpdate(BaseModel):
    name: str
    description: str | None = None 
    price: float = Field(gt=0)
    quantity: int = Field(ge=0)
#Response DTO
class ProductResponse(BaseModel):
    id:int
    name:str
    description:str | None
    price:float
    quantity:int 
    
