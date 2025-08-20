from fastapi import APIRouter, HTTPException

from api.utils.logging import logger
from api.utils.storage import JSONStorage
from api.schemas import ConfigModel

router = APIRouter()


@router.get("/config")
async def get_config():
    try:
        storage = JSONStorage()
        config = storage.load_config()

        if not config:
            return {
                "user": {"agreement_accepted": False},
                "job_preferences": {
                    "keywords": [],
                    "locations": [],
                    "salary_min": None,
                    "salary_max": None,
                    "job_types": [],
                    "experience_levels": [],
                },
                "application_settings": {
                    "auto_apply": True,
                    "max_applications_per_day": 20,
                    "cover_letter_template": "",
                    "cv_path": "",
                },
                "deepseek_api": {"api_key": "", "enabled": False},
            }

        if config.get("user", {}).get("password"):
            config["user"]["password"] = "***"
        if config.get("deepseek_api", {}).get("api_key"):
            config["deepseek_api"]["api_key"] = "***"

        return config
    except Exception as e:
        logger.error(f"Config retrieval failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/config")
async def update_config(config: ConfigModel):
    try:
        storage = JSONStorage()
        config_data = {
            "user": {
                "agreement_accepted": config.agreement_accepted,
                "agreement_timestamp": storage.get_timestamp() if config.agreement_accepted else None,
            },
            "job_preferences": {
                "keywords": config.keywords,
                "excluded_keywords": config.excluded_keywords,
                "locations": config.locations,
                "salary_min": config.salary_min,
                "salary_max": config.salary_max,
                "job_types": config.job_types,
                "experience_levels": config.experience_levels,
                "industries": config.industries,
                "company_size": config.company_size,
                "remote_preference": config.remote_preference,
                "visa_sponsorship": config.visa_sponsorship,
                "minimum_rating": config.minimum_rating,
                "job_listed_on": config.job_listed_on,
                "right_to_work_in_aus": config.right_to_work_in_aus,
            },
            "application_settings": {
                "auto_apply": config.auto_apply,
                "max_applications_per_day": config.max_applications_per_day,
                "cover_letter_template": config.cover_letter_template,
                "cv_path": config.cv_path,
                "resume_filename": config.resume_filename,
                "apply_to_agencies": config.apply_to_agencies,
                "skip_assessment_required": config.skip_assessment_required,
                "minimum_job_age_days": config.minimum_job_age_days,
                "maximum_job_age_days": config.maximum_job_age_days,
                "preferred_application_times": config.preferred_application_times,
            },
            "filters": {
                "excluded_companies": config.excluded_companies,
                "required_benefits": config.required_benefits,
                "avoid_unpaid_trials": config.avoid_unpaid_trials,
                "minimum_description_length": config.minimum_description_length,
                "require_salary_disclosed": config.require_salary_disclosed,
            },
            "smart_matching": {
                "skill_weight": config.skill_weight,
                "location_weight": config.location_weight,
                "salary_weight": config.salary_weight,
                "company_weight": config.company_weight,
                "auto_learn_preferences": config.auto_learn_preferences,
            },
            "deepseek_api": {"api_key": config.deepseek_api_key, "enabled": config.deepseek_enabled},
        }

        storage.save_config(config_data)
        logger.info("Configuration updated successfully")
        return {"message": "Configuration updated successfully"}
    except Exception as e:
        logger.error(f"Config update failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/test-config")
async def test_config():
    try:
        storage = JSONStorage()
        config = storage.load_config()

        if not config.get("user", {}).get("agreement_accepted"):
            return {"success": False, "message": "Terms not accepted"}
        if not config.get("job_preferences", {}).get("keywords"):
            return {"success": False, "message": "No keywords specified"}

        return {"success": True, "message": "Configuration is valid"}
    except Exception as e:
        logger.error(f"Config test failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/config/reset")
async def reset_config():
    try:
        storage = JSONStorage()
        if storage.config_file.exists():
            storage.config_file.unlink()
        storage._create_default_config()
        logger.info("Configuration reset to defaults")
        return {"message": "Configuration reset successfully"}
    except Exception as e:
        logger.error(f"Config reset failed: {e}")
        raise HTTPException(status_code=500, detail=str(e)) 