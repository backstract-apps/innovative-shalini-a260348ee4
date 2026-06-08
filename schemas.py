from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Lists(BaseModel):
    name: str
    color: Optional[str]=None
    user_id: int
    created_at_dt: Optional[Any]=None


class ReadLists(BaseModel):
    name: str
    color: Optional[str]=None
    user_id: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    title: str
    description: Optional[str]=None
    priority: str
    due_date_dt: Optional[Any]=None
    completed_at_dt: Optional[Any]=None
    is_completed: int
    list_id: int
    created_at_dt: Optional[Any]=None


class ReadTasks(BaseModel):
    title: str
    description: Optional[str]=None
    priority: str
    due_date_dt: Optional[Any]=None
    completed_at_dt: Optional[Any]=None
    is_completed: int
    list_id: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserSettings(BaseModel):
    user_id: int
    theme: Optional[str]=None
    default_list_id: Optional[Union[int, float]]=None
    notifications_enabled: int
    created_at_dt: Optional[Any]=None


class ReadUserSettings(BaseModel):
    user_id: int
    theme: Optional[str]=None
    default_list_id: Optional[Union[int, float]]=None
    notifications_enabled: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    username: Optional[str]=None
    email: str
    password: str
    is_active: int
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    username: Optional[str]=None
    email: str
    password: str
    is_active: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    username: Optional[str]=None
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    is_active: int = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    username: Optional[str]=None
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    is_active: int = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLists(BaseModel):
    name: str = Field(..., max_length=100)
    color: Optional[str]=None
    user_id: int = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutListsId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=100)
    color: Optional[str]=None
    user_id: int = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTasks(BaseModel):
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    priority: str = Field(..., max_length=10)
    due_date_dt: Optional[str]=None
    completed_at_dt: Optional[str]=None
    is_completed: Union[int, float] = Field(...)
    list_id: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: str = Field(..., max_length=100)
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    priority: str = Field(..., max_length=10)
    due_date_dt: Optional[str]=None
    completed_at_dt: Optional[str]=None
    is_completed: Union[int, float] = Field(...)
    list_id: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserSettings(BaseModel):
    user_id: Union[int, float] = Field(...)
    theme: Optional[str]=None
    default_list_id: Optional[Union[int, float]]=None
    notifications_enabled: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserSettingsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    theme: Optional[str]=None
    default_list_id: Optional[Union[int, float]]=None
    notifications_enabled: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetListsIdQueryParams(BaseModel):
    """Query parameter validation for get_lists_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteListsIdQueryParams(BaseModel):
    """Query parameter validation for delete_lists_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserSettingsIdQueryParams(BaseModel):
    """Query parameter validation for get_user_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserSettingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
