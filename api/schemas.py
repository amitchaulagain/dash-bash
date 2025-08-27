from typing import Optional, List
from pydantic import BaseModel, Field


class ConfigModel(BaseModel):
    """User configuration model"""
    # User settings
    agreement_accepted: bool = Field(False, description="Terms agreement")

    # Job preferences
    keywords: List[str] = Field(default_factory=list, description="Job search keywords")
    excluded_keywords: List[str] = Field(default_factory=list, description="Keywords to exclude")
    locations: List[str] = Field(default_factory=list, description="Preferred locations")
    salary_min: Optional[int] = Field(None, description="Minimum salary")
    salary_max: Optional[int] = Field(None, description="Maximum salary")
    job_types: str = Field("full-time", description="Job type")
    experience_levels: str = Field("any", description="Experience level")
    industries: List[str] = Field(default_factory=list, description="Preferred industries")
    company_size: List[str] = Field(default_factory=list, description="Company size preferences")
    remote_preference: str = Field("any", description="Remote work preference")
    visa_sponsorship: bool = Field(False, description="Requires visa sponsorship")
    minimum_rating: float = Field(3.5, description="Minimum company rating")
    job_listed_on: str = Field("any", description="Job listing date filter")
    right_to_work_in_aus: str = Field("citizen", description="Right to work in Australia status")

    # Application settings
    auto_apply: bool = Field(True, description="Auto-apply to jobs")
    max_applications_per_day: int = Field(1, description="Daily application limit")
    cover_letter_template: str = Field("", description="Cover letter template")
    cv_path: str = Field("", description="CV file path")
    resume_filename: str = Field("", description="Resume filename")
    apply_to_agencies: bool = Field(False, description="Apply to recruitment agencies")
    skip_assessment_required: bool = Field(True, description="Skip jobs requiring assessments")
    minimum_job_age_days: int = Field(1, description="Minimum job age in days")
    maximum_job_age_days: int = Field(7, description="Maximum job age in days")
    preferred_application_times: List[str] = Field(default_factory=list, description="Preferred application times")

    # Filters
    excluded_companies: List[str] = Field(default_factory=list, description="Companies to exclude")
    required_benefits: List[str] = Field(default_factory=list, description="Required benefits")
    avoid_unpaid_trials: bool = Field(True, description="Avoid unpaid trial positions")
    minimum_description_length: int = Field(100, description="Minimum job description length")
    require_salary_disclosed: bool = Field(False, description="Require salary to be disclosed")

    # Smart matching
    skill_weight: float = Field(0.4, description="Weight for skill matching")
    location_weight: float = Field(0.2, description="Weight for location matching")
    salary_weight: float = Field(0.3, description="Weight for salary matching")
    company_weight: float = Field(0.1, description="Weight for company matching")
    auto_learn_preferences: bool = Field(True, description="Auto-learn from user preferences")

    # DeepSeek API
    deepseek_api_key: str = Field("", description="DeepSeek API key")
    deepseek_enabled: bool = Field(False, description="Enable DeepSeek features")


class StatusResponse(BaseModel):
    """Bot status response"""
    running: bool
    current_task: str
    timestamp: str
    jobs_found: int = 0
    applications_sent: int = 0
    errors: int = 0
    platform: str = "seek"


class LogEntry(BaseModel):
    """Log entry model"""
    timestamp: str
    level: str
    message: str
    module: str 