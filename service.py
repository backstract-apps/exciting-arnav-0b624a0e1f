from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_campaigns(request: Request, db: Session):

    query = db.query(models.Campaigns)

    campaigns_all = query.all()
    campaigns_all = (
        [new_data.to_dict() for new_data in campaigns_all]
        if campaigns_all
        else campaigns_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_all": campaigns_all},
    }
    return res


async def get_campaigns_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Campaigns)
    query = query.filter(and_(models.Campaigns.id == id))

    campaigns_one = query.first()

    campaigns_one = (
        (
            campaigns_one.to_dict()
            if hasattr(campaigns_one, "to_dict")
            else vars(campaigns_one)
        )
        if campaigns_one
        else campaigns_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_one": campaigns_one},
    }
    return res


async def post_campaigns(
    request: Request,
    db: Session,
    raw_data: schemas.PostCampaigns,
):
    brand_id: Union[int, float] = raw_data.brand_id
    title: str = raw_data.title
    status: str = raw_data.status
    total_value: float = raw_data.total_value
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "status": status,
        "brand_id": brand_id,
        "total_value": total_value,
        "created_at_dt": created_at_dt,
    }
    new_campaigns = models.Campaigns(**record_to_be_added)
    db.add(new_campaigns)
    db.commit()
    # db.refresh(new_campaigns)
    campaigns_inserted_record = new_campaigns.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_inserted_record": campaigns_inserted_record},
    }
    return res


async def put_campaigns_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCampaignsId,
):
    id: Union[int, float] = raw_data.id
    brand_id: Union[int, float] = raw_data.brand_id
    title: str = raw_data.title
    status: str = raw_data.status
    total_value: float = raw_data.total_value
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Campaigns)
    query = query.filter(and_(models.Campaigns.id == id))
    campaigns_edited_record = query.first()

    if campaigns_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "status": status,
            "brand_id": brand_id,
            "total_value": total_value,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(campaigns_edited_record, key, value)

        db.commit()

        # db.refresh(campaigns_edited_record)

        campaigns_edited_record = (
            campaigns_edited_record.to_dict()
            if hasattr(campaigns_edited_record, "to_dict")
            else vars(campaigns_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_edited_record": campaigns_edited_record},
    }
    return res


async def delete_campaigns_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Campaigns)
    query = query.filter(and_(models.Campaigns.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        campaigns_deleted = record_to_delete.to_dict()
    else:
        campaigns_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_deleted": campaigns_deleted},
    }
    return res


async def get_revenue(request: Request, db: Session):

    query = db.query(models.Revenue)

    revenue_all = query.all()
    revenue_all = (
        [new_data.to_dict() for new_data in revenue_all] if revenue_all else revenue_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"revenue_all": revenue_all},
    }
    return res


async def get_revenue_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Revenue)
    query = query.filter(and_(models.Revenue.id == id))

    revenue_one = query.first()

    revenue_one = (
        (
            revenue_one.to_dict()
            if hasattr(revenue_one, "to_dict")
            else vars(revenue_one)
        )
        if revenue_one
        else revenue_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"revenue_one": revenue_one},
    }
    return res


async def post_revenue(
    request: Request,
    db: Session,
    raw_data: schemas.PostRevenue,
):
    campaign_id: Union[int, float] = raw_data.campaign_id
    amount: float = raw_data.amount
    source_type: str = raw_data.source_type
    received_at_dt: str = convert_to_datetime(raw_data.received_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "amount": amount,
        "campaign_id": campaign_id,
        "source_type": source_type,
        "created_at_dt": created_at_dt,
        "received_at_dt": received_at_dt,
    }
    new_revenue = models.Revenue(**record_to_be_added)
    db.add(new_revenue)
    db.commit()
    # db.refresh(new_revenue)
    revenue_inserted_record = new_revenue.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"revenue_inserted_record": revenue_inserted_record},
    }
    return res


async def put_revenue_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutRevenueId,
):
    id: Union[int, float] = raw_data.id
    campaign_id: Union[int, float] = raw_data.campaign_id
    amount: float = raw_data.amount
    source_type: str = raw_data.source_type
    received_at_dt: str = convert_to_datetime(raw_data.received_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Revenue)
    query = query.filter(and_(models.Revenue.id == id))
    revenue_edited_record = query.first()

    if revenue_edited_record:
        for key, value in {
            "id": id,
            "amount": amount,
            "campaign_id": campaign_id,
            "source_type": source_type,
            "created_at_dt": created_at_dt,
            "received_at_dt": received_at_dt,
        }.items():
            setattr(revenue_edited_record, key, value)

        db.commit()

        # db.refresh(revenue_edited_record)

        revenue_edited_record = (
            revenue_edited_record.to_dict()
            if hasattr(revenue_edited_record, "to_dict")
            else vars(revenue_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"revenue_edited_record": revenue_edited_record},
    }
    return res


async def delete_revenue_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Revenue)
    query = query.filter(and_(models.Revenue.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        revenue_deleted = record_to_delete.to_dict()
    else:
        revenue_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"revenue_deleted": revenue_deleted},
    }
    return res


async def get_content_items(request: Request, db: Session):

    query = db.query(models.ContentItems)

    content_items_all = query.all()
    content_items_all = (
        [new_data.to_dict() for new_data in content_items_all]
        if content_items_all
        else content_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"content_items_all": content_items_all},
    }
    return res


async def get_content_items_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ContentItems)
    query = query.filter(and_(models.ContentItems.id == id))

    content_items_one = query.first()

    content_items_one = (
        (
            content_items_one.to_dict()
            if hasattr(content_items_one, "to_dict")
            else vars(content_items_one)
        )
        if content_items_one
        else content_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"content_items_one": content_items_one},
    }
    return res


async def post_content_items(
    request: Request,
    db: Session,
    raw_data: schemas.PostContentItems,
):
    campaign_id: Union[int, float] = raw_data.campaign_id
    platform: str = raw_data.platform
    post_type: str = raw_data.post_type
    scheduled_at_dt: str = convert_to_datetime(raw_data.scheduled_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "platform": platform,
        "post_type": post_type,
        "campaign_id": campaign_id,
        "created_at_dt": created_at_dt,
        "scheduled_at_dt": scheduled_at_dt,
    }
    new_content_items = models.ContentItems(**record_to_be_added)
    db.add(new_content_items)
    db.commit()
    # db.refresh(new_content_items)
    content_items_inserted_record = new_content_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"content_items_inserted_record": content_items_inserted_record},
    }
    return res


async def put_content_items_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutContentItemsId,
):
    id: Union[int, float] = raw_data.id
    campaign_id: Union[int, float] = raw_data.campaign_id
    platform: str = raw_data.platform
    post_type: str = raw_data.post_type
    scheduled_at_dt: str = convert_to_datetime(raw_data.scheduled_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ContentItems)
    query = query.filter(and_(models.ContentItems.id == id))
    content_items_edited_record = query.first()

    if content_items_edited_record:
        for key, value in {
            "id": id,
            "platform": platform,
            "post_type": post_type,
            "campaign_id": campaign_id,
            "created_at_dt": created_at_dt,
            "scheduled_at_dt": scheduled_at_dt,
        }.items():
            setattr(content_items_edited_record, key, value)

        db.commit()

        # db.refresh(content_items_edited_record)

        content_items_edited_record = (
            content_items_edited_record.to_dict()
            if hasattr(content_items_edited_record, "to_dict")
            else vars(content_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"content_items_edited_record": content_items_edited_record},
    }
    return res


async def delete_content_items_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ContentItems)
    query = query.filter(and_(models.ContentItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        content_items_deleted = record_to_delete.to_dict()
    else:
        content_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"content_items_deleted": content_items_deleted},
    }
    return res


async def get_brands(request: Request, db: Session):

    query = db.query(models.Brands)

    brands_all = query.all()
    brands_all = (
        [new_data.to_dict() for new_data in brands_all] if brands_all else brands_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"brands_all": brands_all},
    }
    return res


async def get_brands_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Brands)
    query = query.filter(and_(models.Brands.id == id))

    brands_one = query.first()

    brands_one = (
        (brands_one.to_dict() if hasattr(brands_one, "to_dict") else vars(brands_one))
        if brands_one
        else brands_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"brands_one": brands_one},
    }
    return res


async def post_brands(
    request: Request,
    db: Session,
    raw_data: schemas.PostBrands,
):
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    industry: str = raw_data.industry
    contact_email: str = raw_data.contact_email
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "user_id": user_id,
        "industry": industry,
        "contact_email": contact_email,
        "created_at_dt": created_at_dt,
    }
    new_brands = models.Brands(**record_to_be_added)
    db.add(new_brands)
    db.commit()
    # db.refresh(new_brands)
    brands_inserted_record = new_brands.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"brands_inserted_record": brands_inserted_record},
    }
    return res


async def put_brands_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutBrandsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    industry: str = raw_data.industry
    contact_email: str = raw_data.contact_email
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Brands)
    query = query.filter(and_(models.Brands.id == id))
    brands_edited_record = query.first()

    if brands_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "user_id": user_id,
            "industry": industry,
            "contact_email": contact_email,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(brands_edited_record, key, value)

        db.commit()

        # db.refresh(brands_edited_record)

        brands_edited_record = (
            brands_edited_record.to_dict()
            if hasattr(brands_edited_record, "to_dict")
            else vars(brands_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"brands_edited_record": brands_edited_record},
    }
    return res


async def delete_brands_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Brands)
    query = query.filter(and_(models.Brands.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        brands_deleted = record_to_delete.to_dict()
    else:
        brands_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"brands_deleted": brands_deleted},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res
