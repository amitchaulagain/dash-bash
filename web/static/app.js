/**
 * Seek Bot Dashboard Frontend
 * Alpine.js application for bot control and monitoring
 */

import { createInitialState, createDefaultConfig } from './app/state.js';
import * as api from './app/api.js';
import {
  parseCommaSeparated,
  arrayToCommaSeparated,
  validateConfig as validateConfigUtil,
  downloadJson,
  computeJobsToday,
  computeAvgSalary,
  countRemoteJobs,
  computeResponseRate,
  countInterviews,
  countAppliedThisWeek
} from './app/utils.js';

export function seekBot() {
  const baseState = createInitialState();

  return {
    ...baseState,

    // Initialization
    async init() {
      console.log('🚀 Initializing Seek Bot Dashboard');
      await this.loadConfig();
      await this.refreshStatus();
      await this.loadData();
      setInterval(() => this.refreshStatus(), 300000); // Refresh every 5 minutes
    },

    // Load current config from backend
    async loadConfig() {
      try {
        const data = await api.getConfig();
        this.config = data;

        // Convert arrays to text for form inputs
        this.keywordsText = arrayToCommaSeparated(this.config.job_preferences.keywords || []);
        this.excludedKeywordsText = arrayToCommaSeparated(this.config.job_preferences.excluded_keywords || []);
        this.locationsText = arrayToCommaSeparated(this.config.job_preferences.locations || []);
        this.excludedCompaniesText = arrayToCommaSeparated(this.config.filters?.excluded_companies || []);

        // Handle single-value dropdowns
        this.industrySelection = this.config.job_preferences.industries?.[0] || '';
        this.jobListedOn = this.config.job_preferences.job_listed_on || '';
      } catch (err) {
        console.error('❌ Failed to load config:', err);
      }
    },

    // Save config to backend
    async updateConfig() {
      this.savingConfig = true;
      try {
        // Parse text inputs back to arrays
        this.config.job_preferences.keywords = parseCommaSeparated(this.keywordsText);
        this.config.job_preferences.excluded_keywords = parseCommaSeparated(this.excludedKeywordsText);
        this.config.job_preferences.locations = parseCommaSeparated(this.locationsText);
        this.config.filters.excluded_companies = parseCommaSeparated(this.excludedCompaniesText);

        // Handle single-value dropdowns
        this.config.job_preferences.industries = this.industrySelection ? [this.industrySelection] : [];
        this.config.job_preferences.job_listed_on = this.jobListedOn;

        const payload = {
          // User settings
          agreement_accepted: this.config.user.agreement_accepted,

          // Job preferences
          keywords: this.config.job_preferences.keywords,
          excluded_keywords: this.config.job_preferences.excluded_keywords,
          locations: this.config.job_preferences.locations,
          salary_min: this.config.job_preferences.salary_min,
          salary_max: this.config.job_preferences.salary_max,
          job_types: this.config.job_preferences.job_types,
          experience_levels: this.config.job_preferences.experience_levels,
          industries: this.config.job_preferences.industries,
          company_size: this.config.job_preferences.company_size,
          remote_preference: this.config.job_preferences.remote_preference,
          visa_sponsorship: this.config.job_preferences.visa_sponsorship,
          minimum_rating: this.config.job_preferences.minimum_rating,
          job_listed_on: this.config.job_preferences.job_listed_on,
          right_to_work_in_aus: this.config.job_preferences.right_to_work_in_aus,

          // Application settings
          auto_apply: this.config.application_settings.auto_apply,
          max_applications_per_day: this.config.application_settings.max_applications_per_day,
          cover_letter_template: this.config.application_settings.cover_letter_template,
          cv_path: this.config.application_settings.cv_path,
          resume_filename: this.config.application_settings.resume_filename,
          apply_to_agencies: this.config.application_settings.apply_to_agencies,
          skip_assessment_required: this.config.application_settings.skip_assessment_required,
          minimum_job_age_days: this.config.application_settings.minimum_job_age_days,
          maximum_job_age_days: this.config.application_settings.maximum_job_age_days,
          preferred_application_times: this.config.application_settings.preferred_application_times,

          // Filters
          excluded_companies: this.config.filters.excluded_companies,
          required_benefits: this.config.filters.required_benefits,
          avoid_unpaid_trials: this.config.filters.avoid_unpaid_trials,
          minimum_description_length: this.config.filters.minimum_description_length,
          require_salary_disclosed: this.config.filters.require_salary_disclosed,

          // Smart matching
          skill_weight: this.config.smart_matching.skill_weight,
          location_weight: this.config.smart_matching.location_weight,
          salary_weight: this.config.smart_matching.salary_weight,
          company_weight: this.config.smart_matching.company_weight,
          auto_learn_preferences: this.config.smart_matching.auto_learn_preferences,

          // DeepSeek API
          deepseek_api_key: this.config.deepseek_api.api_key,
          deepseek_enabled: this.config.deepseek_api.enabled
        };

        const result = await api.postConfig(payload);
        console.log('✅ Config saved:', result);
      } catch (err) {
        console.error('❌ Failed to update config:', err);
      } finally {
        this.savingConfig = false;
      }
    },

    // Refresh bot status
    async refreshStatus() {
      try {
        this.status = await api.getStatus();
      } catch (err) {
        console.error('❌ Failed to fetch status:', err);
      }
    },

    // Load all persistent data
    async loadData() {
      try {
        const [jobsData, appliedData, logsData] = await Promise.all([
          api.getJobs(),
          api.getApplied(),
          api.getLogs()
        ]);
        this.jobs = jobsData.jobs || [];
        this.applied = appliedData.applied || [];
        this.logs = logsData.logs || [];
      } catch (err) {
        console.error('❌ Failed to load data:', err);
      }
    },

    // Clear specific data
    async clearData(type) {
      try {
        await api.deleteData(type);
        console.log(`🧹 Cleared ${type}`);
        await this.loadData();
      } catch (err) {
        console.error(`❌ Failed to clear ${type}:`, err);
      }
    },

    // Start the bot
    async startBot() {
      this.startingBot = true;
      try {
        const result = await api.postStart();
        console.log('🚀 Bot started:', result);
        await this.refreshStatus();
      } catch (err) {
        console.error('❌ Failed to start bot:', err);
      } finally {
        this.startingBot = false;
      }
    },

    // Start the bot with platform selection
    async startBotWithPlatform() {
      this.startingBot = true;
      try {
        const result = await api.postStart(this.selectedPlatform);
        console.log(`🚀 Bot started for ${this.selectedPlatform}:`, result);
        await this.refreshStatus();
        this.showPlatformModal = false;
      } catch (err) {
        console.error('❌ Failed to start bot:', err);
      } finally {
        this.startingBot = false;
      }
    },

    // Stop the bot
    async stopBot() {
      this.stoppingBot = true;
      try {
        const result = await api.postStop();
        console.log('⏹️ Bot stopped:', result);
        await this.refreshStatus();
      } catch (err) {
        console.error('❌ Failed to stop bot:', err);
      } finally {
        this.stoppingBot = false;
      }
    },

    // Force stop the bot (emergency)
    async forceStopBot() {
      if (!confirm('🚨 Force stop will kill all bot processes immediately. Continue?')) {
        return;
      }
      
      this.stoppingBot = true;
      try {
        const result = await api.postForceStop();
        console.log('🚨 Bot force stopped:', result);
        await this.refreshStatus();
      } catch (err) {
        console.error('❌ Failed to force stop bot:', err);
      } finally {
        this.stoppingBot = false;
      }
    },

    // Form validation
    validateConfig() {
      return validateConfigUtil(this.config, this.keywordsText);
    },

    // Reset form to defaults
    resetForm() {
      if (confirm('Are you sure you want to reset all configuration to defaults?')) {
        this.config = createDefaultConfig();

        // Reset form helper text fields
        this.keywordsText = '';
        this.excludedKeywordsText = '';
        this.locationsText = '';
        this.excludedCompaniesText = '';
        this.industrySelection = '';
        this.jobListedOn = 'any';
      }
    },

    // Export/Import functions
    exportConfig() {
      downloadJson('seek-bot-config.json', this.config);
    },

    importConfig() {
      const input = document.createElement('input');
      input.type = 'file';
      input.accept = '.json';
      input.onchange = (e) => {
        const file = e.target.files[0];
        if (file) {
          const reader = new FileReader();
          reader.onload = (event) => {
            try {
              const config = JSON.parse(event.target.result);
              this.config = config;
              this.updateConfig();
            } catch (err) {
              alert('Invalid configuration file');
            }
          };
          reader.readAsText(file);
        }
      };
      input.click();
    },

    resetConfig() {
      if (confirm('This will reset all configuration to defaults. Continue?')) {
        api.postResetConfig()
          .then(() => this.loadConfig())
          .catch(err => console.error('Reset failed:', err));
      }
    },

    // Data filtering and computed properties
    get filteredJobs() {
      return this.jobs.filter(job => {
        if (this.jobsSearch && !job.title.toLowerCase().includes(this.jobsSearch.toLowerCase())) {
          return false;
        }
        return true;
      });
    },

    get filteredApplied() {
      return this.applied.filter(app => {
        if (this.appliedFilter === 'all') return true;
        return app.status === this.appliedFilter;
      });
    },

    get filteredLogs() {
      return this.logs.filter(log => {
        if (this.logLevel === 'all') return true;
        return log.level === this.logLevel;
      });
    },

    // Computed stats
    get jobsToday() {
      return computeJobsToday(this.jobs);
    },

    get avgSalary() {
      return computeAvgSalary(this.jobs);
    },

    get remoteJobs() {
      return countRemoteJobs(this.jobs);
    },

    get responseRate() {
      return computeResponseRate(this.applied);
    },

    get interviewCount() {
      return countInterviews(this.applied);
    },

    get appliedThisWeek() {
      return countAppliedThisWeek(this.applied);
    },

    // Job actions
    viewJob(job) {
      window.open(job.url, '_blank');
    },

    async applyToJob(job) {
      try {
        const result = await api.postApply(job.id);
        if (result.success) {
          job.applied = true;
          await this.loadData();
        }
      } catch (err) {
        console.error('❌ Failed to apply to job:', err);
      }
    },

    blacklistJob(job) {
      if (confirm(`Blacklist ${job.company}?`)) {
        if (!this.config.filters.excluded_companies.includes(job.company)) {
          this.config.filters.excluded_companies.push(job.company);
          this.updateConfig();
        }
      }
    },

    // Bulk actions
    get selectedJobs() {
      return this.jobs.filter(job => job.selected);
    },

    selectAllJobs(event) {
      this.jobs.forEach(job => (job.selected = event.target.checked));
    },

    async bulkApply() {
      for (const job of this.selectedJobs) {
        await this.applyToJob(job);
      }
    },

    bulkBlacklist() {
      if (confirm(`Blacklist ${this.selectedJobs.length} companies?`)) {
        this.selectedJobs.forEach(job => {
          if (!this.config.filters.excluded_companies.includes(job.company)) {
            this.config.filters.excluded_companies.push(job.company);
          }
        });
        this.updateConfig();
      }
    },

    // Data export
    exportData(type) {
      let data;
      switch (type) {
        case 'jobs':
          data = this.jobs;
          break;
        case 'applied':
          data = this.applied;
          break;
        case 'logs':
          data = this.logs;
          break;
        default:
          data = { jobs: this.jobs, applied: this.applied, logs: this.logs };
      }

      downloadJson(
        `seek-bot-${type}-${new Date().toISOString().split('T')[0]}.json`,
        data
      );
    },

    refreshData() {
      this.loadData();
    },

    // Resume upload handler
    async handleResumeUpload(event) {
      const file = event.target.files[0];
      if (!file) return;

      // Validate file type
      const allowedTypes = [
        'application/pdf',
        'application/msword',
        'application/vnd.openxmlformats-officedocument.wordprocessingml.document'
      ];
      if (!allowedTypes.includes(file.type)) {
        alert('Please upload a PDF, DOC, or DOCX file');
        event.target.value = '';
        return;
      }

      // Validate file size (max 5MB)
      if (file.size > 5 * 1024 * 1024) {
        alert('File size must be less than 5MB');
        event.target.value = '';
        return;
      }

      try {
        const result = await api.uploadResume(file);

        if (result.success) {
          this.config.application_settings.resume_filename = result.filename;
          this.config.application_settings.cv_path = result.filepath;
          console.log('✅ Resume uploaded successfully:', result.filename);
        } else {
          alert('Failed to upload resume: ' + (result.error || 'Unknown error'));
          event.target.value = '';
        }
      } catch (error) {
        console.error('❌ Resume upload failed:', error);
        alert('Failed to upload resume. Please try again.');
        event.target.value = '';
      }
    }
  };
}

// Expose for Alpine x-data usage
window.seekBot = seekBot;
