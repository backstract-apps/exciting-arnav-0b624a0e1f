from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Brands(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    industry: Optional[str]=None
    contact_email: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadBrands(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    industry: Optional[str]=None
    contact_email: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Campaigns(BaseModel):
    brand_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    status: Optional[str]=None
    total_value: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadCampaigns(BaseModel):
    brand_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    status: Optional[str]=None
    total_value: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ContentItems(BaseModel):
    campaign_id: Optional[Union[int, float]]=None
    platform: Optional[str]=None
    post_type: Optional[str]=None
    scheduled_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadContentItems(BaseModel):
    campaign_id: Optional[Union[int, float]]=None
    platform: Optional[str]=None
    post_type: Optional[str]=None
    scheduled_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Revenue(BaseModel):
    campaign_id: Optional[Union[int, float]]=None
    amount: Optional[float]=None
    source_type: Optional[str]=None
    received_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadRevenue(BaseModel):
    campaign_id: Optional[Union[int, float]]=None
    amount: Optional[float]=None
    source_type: Optional[str]=None
    received_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostCampaigns(BaseModel):
    brand_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    status: Optional[str]=None
    total_value: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCampaignsId(BaseModel):
    id: Union[int, float] = Field(...)
    brand_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    status: Optional[str]=None
    total_value: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRevenue(BaseModel):
    campaign_id: Optional[Union[int, float]]=None
    amount: Optional[Any]=None
    source_type: Optional[str]=None
    received_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRevenueId(BaseModel):
    id: Union[int, float] = Field(...)
    campaign_id: Optional[Union[int, float]]=None
    amount: Optional[Any]=None
    source_type: Optional[str]=None
    received_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostContentItems(BaseModel):
    campaign_id: Optional[Union[int, float]]=None
    platform: Optional[str]=None
    post_type: Optional[str]=None
    scheduled_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutContentItemsId(BaseModel):
    id: Union[int, float] = Field(...)
    campaign_id: Optional[Union[int, float]]=None
    platform: Optional[str]=None
    post_type: Optional[str]=None
    scheduled_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostBrands(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    industry: Optional[str]=None
    contact_email: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBrandsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    industry: Optional[str]=None
    contact_email: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetCampaignsIdQueryParams(BaseModel):
    """Query parameter validation for get_campaigns_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCampaignsIdQueryParams(BaseModel):
    """Query parameter validation for delete_campaigns_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRevenueIdQueryParams(BaseModel):
    """Query parameter validation for get_revenue_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRevenueIdQueryParams(BaseModel):
    """Query parameter validation for delete_revenue_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetContentItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_content_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteContentItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_content_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBrandsIdQueryParams(BaseModel):
    """Query parameter validation for get_brands_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBrandsIdQueryParams(BaseModel):
    """Query parameter validation for delete_brands_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
