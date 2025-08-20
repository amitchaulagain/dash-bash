import json
import os
from datetime import datetime
from typing import Dict, List, Any

class JSONStorage:
    def __init__(self, data_dir="data"):
        self.data_dir = data_dir
        os.makedirs(data_dir, exist_ok=True)
    
    def ensure_data_files(self):
        """Ensure all required data files exist"""
        files = [
            "applied_jobs.json",
            "config.json",
            "job_preferences.json",
            "jobs.json",
            "logs.json"
        ]
        
        for file in files:
            file_path = os.path.join(self.data_dir, file)
            if not os.path.exists(file_path):
                with open(file_path, 'w') as f:
                    json.dump([], f)
    
    def load_applied_jobs(self) -> List[Dict[str, Any]]:
        """Load applied jobs data"""
        file_path = os.path.join(self.data_dir, "applied_jobs.json")
        try:
            with open(file_path, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []
    
    def save_applied_jobs(self, data: List[Dict[str, Any]]):
        """Save applied jobs data"""
        file_path = os.path.join(self.data_dir, "applied_jobs.json")
        with open(file_path, 'w') as f:
            json.dump(data, f, indent=2)
    
    def load_config(self) -> Dict[str, Any]:
        """Load configuration data"""
        file_path = os.path.join(self.data_dir, "config.json")
        try:
            with open(file_path, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return {}
    
    def save_config(self, data: Dict[str, Any]):
        """Save configuration data"""
        file_path = os.path.join(self.data_dir, "config.json")
        with open(file_path, 'w') as f:
            json.dump(data, f, indent=2)
    
    def get_timestamp(self) -> str:
        """Get current timestamp"""
        return datetime.now().isoformat()
    
    def load_jobs(self) -> List[Dict[str, Any]]:
        """Load jobs data"""
        file_path = os.path.join(self.data_dir, "jobs.json")
        try:
            with open(file_path, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []
    
    def save_jobs(self, data: List[Dict[str, Any]]):
        """Save jobs data"""
        file_path = os.path.join(self.data_dir, "jobs.json")
        with open(file_path, 'w') as f:
            json.dump(data, f, indent=2)
    
    def load_logs(self) -> List[Dict[str, Any]]:
        """Load logs data"""
        file_path = os.path.join(self.data_dir, "logs.json")
        try:
            with open(file_path, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []
    
    def save_logs(self, data: List[Dict[str, Any]]):
        """Save logs data"""
        file_path = os.path.join(self.data_dir, "logs.json")
        with open(file_path, 'w') as f:
            json.dump(data, f, indent=2)
    
    def is_job_applied(self, job_id: str) -> bool:
        """Check if job has been applied to"""
        applied_jobs = self.load_applied_jobs()
        return any(job.get("id") == job_id for job in applied_jobs)
    
    def save_applied_job(self, job_data: Dict[str, Any]) -> bool:
        """Save an applied job"""
        try:
            applied_jobs = self.load_applied_jobs()
            job_data["applied_date"] = self.get_timestamp()
            applied_jobs.append(job_data)
            self.save_applied_jobs(applied_jobs)
            return True
        except Exception:
            return False
    
    def clear_jobs(self):
        """Clear jobs data"""
        self.save_jobs([])
    
    def clear_applied_jobs(self):
        """Clear applied jobs data"""
        self.save_applied_jobs([])
    
    def clear_logs(self):
        """Clear logs data"""
        self.save_logs([])
    
    def clear_all_data(self):
        """Clear all data"""
        self.clear_jobs()
        self.clear_applied_jobs()
        self.clear_logs() 