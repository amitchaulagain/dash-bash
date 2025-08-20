export function createDefaultConfig() {
  return {
    user: {
      agreement_accepted: false,
      agreement_timestamp: null
    },
    job_preferences: {
      keywords: [],
      excluded_keywords: [],
      locations: [],
      salary_min: null,
      salary_max: null,
      job_types: 'any',
      experience_levels: 'any',
      industries: [],
      company_size: [],
      remote_preference: 'any',
      visa_sponsorship: false,
      minimum_rating: 3.5,
      job_listed_on: 'any',
      right_to_work_in_aus: 'citizen'
    },
    application_settings: {
      auto_apply: true,
      max_applications_per_day: 1,
      cover_letter_template: '',
      cv_path: '',
      resume_filename: '',
      apply_to_agencies: false,
      skip_assessment_required: true,
      minimum_job_age_days: 1,
      maximum_job_age_days: 7,
      preferred_application_times: []
    },
    filters: {
      excluded_companies: [],
      required_benefits: [],
      avoid_unpaid_trials: true,
      minimum_description_length: 100,
      require_salary_disclosed: false
    },
    smart_matching: {
      skill_weight: 0.4,
      location_weight: 0.2,
      salary_weight: 0.3,
      company_weight: 0.1,
      auto_learn_preferences: true
    },
    deepseek_api: {
      api_key: '',
      enabled: false
    }
  };
}

export function createInitialState() {
  return {
    // Status
    status: {
      running: false,
      current_task: 'idle',
      timestamp: '',
      jobs_found: 0,
      applications_sent: 0,
      errors: 0
    },

    // Config
    config: createDefaultConfig(),

    // Data
    jobs: [],
    applied: [],
    logs: [],

    // UI State
    activeTab: 'jobs',
    startingBot: false,
    stoppingBot: false,
    savingConfig: false,

    // Form helpers
    keywordsText: '',
    excludedKeywordsText: '',
    locationsText: '',
    excludedCompaniesText: '',
    industrySelection: '',
    jobListedOn: '',
    toggleAdvanced: false,

    // Filters
    jobsSearch: '',
    jobsFilter: 'all',
    appliedFilter: 'all',
    logLevel: 'all',

    // Analytics placeholder
    analytics: {
      totalJobs: 0,
      jobsToday: 0,
      totalApplications: 0,
      successRate: 0,
      avgSalary: 0,
      salaryRange: '',
      responseRate: 0,
      avgResponseTime: '',
      topCompanies: []
    }
  };
} 