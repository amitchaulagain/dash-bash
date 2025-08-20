let resumeData = {};
let saveTimeout;

// Initialize the resume with default content
function initializeResume() {
  addEducation();
  addWorkExperience();
  addProject();
  addActivity();

  // Set up auto-save listeners
  document.addEventListener("input", handleInput);
  document.addEventListener("blur", handleInput, true);
}

function handleInput(e) {
  if (e.target.classList.contains("editable-field")) {
    clearTimeout(saveTimeout);
    saveTimeout = setTimeout(() => {
      saveData();
      showSaveStatus();
    }, 500);
  }
}

function saveData() {
  // Collect all editable field data
  const editableFields = document.querySelectorAll(".editable-field");
  resumeData = {};

  editableFields.forEach((field) => {
    const fieldName = field.getAttribute("data-field");
    if (fieldName) {
      resumeData[fieldName] = field.textContent || field.innerText;
    }
  });

  console.log("Resume data saved:", resumeData);
}

function showSaveStatus() {
  const status = document.getElementById("save-status");
  status.classList.remove("opacity-0");
  setTimeout(() => {
    status.classList.add("opacity-0");
  }, 2000);
}

function addEducation() {
  const container = document.getElementById("education-container");
  const educationHTML = `
                <div class="education-item relative">
                    <button class="btn btn-xs btn-error remove-btn absolute -top-1 -right-1 z-10" onclick="removeElement(this.parentElement)">×</button>
                    <div class="institution-header clearfix">
                        <span class="editable-field font-bold" contenteditable="true" data-placeholder="RESUME WORDED UNIVERSITY"></span>
                        <span class="date-location">
                            <span class="editable-field" contenteditable="true" data-placeholder="Boston, MA"></span>
                        </span>
                    </div>
                    <div class="text-xs mb-1">
                        <span class="editable-field" contenteditable="true" data-placeholder="Bachelor of Engineering"></span>
                    </div>
                    <div class="text-xs mb-1">
                        <span class="editable-field" contenteditable="true" data-placeholder="Major in Computer Science; Minors in Mathematics and Psychology"></span>
                    </div>
                    <div class="text-xs mb-1">
                        <span class="editable-field" contenteditable="true" data-placeholder="Cumulative GPA: 3.93/4.0; Dean's List 2015-2016"></span>
                        <span class="date-location">
                            <span class="editable-field" contenteditable="true" data-placeholder="Expected May 2019"></span>
                        </span>
                    </div>
                    <div class="text-xs">
                        <span class="editable-field" contenteditable="true" data-placeholder="Relevant Coursework: Data Analysis, Software Engineering; Operating Systems; Algorithms; Artificial Intelligence"></span>
                    </div>
                    <div class="mt-2 text-xs">
                        <div class="institution-header clearfix">
                            <span class="editable-field font-bold" contenteditable="true" data-placeholder="LONDON SCHOOL OF ECONOMICS AND POLITICAL SCIENCE"></span>
                            <span class="date-location">
                                <span class="editable-field" contenteditable="true" data-placeholder="New York, NY"></span>
                            </span>
                        </div>
                        <div class="text-xs">
                            <span class="editable-field" contenteditable="true" data-placeholder="Study Abroad Program in International Business and Globalization"></span>
                            <span class="date-location">
                                <span class="editable-field" contenteditable="true" data-placeholder="Jul 2016 - Jul 2017"></span>
                            </span>
                        </div>
                    </div>
                </div>
            `;
  container.insertAdjacentHTML("beforeend", educationHTML);
}

function addWorkExperience() {
  const container = document.getElementById("work-experience-container");
  const experienceHTML = `
                <div class="work-item relative">
                    <button class="btn btn-xs btn-error remove-btn absolute -top-1 -right-1 z-10" onclick="removeElement(this.parentElement)">×</button>
                    <div class="job-header clearfix">
                        <span class="editable-field font-bold" contenteditable="true" data-placeholder="RESUME WORDED & CO."></span>
                        <span class="text-xs"> (</span><span class="editable-field text-xs" contenteditable="true" data-placeholder="8 employee venture-backed recruitment startup"></span><span class="text-xs">)</span>
                        <span class="date-location">
                            <span class="editable-field" contenteditable="true" data-placeholder="New York, NY"></span>
                        </span>
                    </div>
                    <div class="text-xs mb-1">
                        <span class="editable-field italic" contenteditable="true" data-placeholder="Data Science Intern"></span>
                        <span class="date-location">
                            <span class="editable-field" contenteditable="true" data-placeholder="Jun 2017 – Sep 2017"></span>
                        </span>
                    </div>
                    <div class="bullet-points">
                        <div class="bullet-point bullet-item editable-field text-xs" contenteditable="true" data-placeholder="Built Tableau dashboard to visualize core business KPIs (e.g. Monthly Recurring Revenue), saving 10 hours per week of manual reporting work">
                        </div>
                        <div class="bullet-point bullet-item editable-field text-xs" contenteditable="true" data-placeholder="Aggregated unstructured data from 20+ sources to build the foundation of a new product; led to $100,000 in new revenue">
                        </div>
                        <div class="bullet-point bullet-item editable-field text-xs" contenteditable="true" data-placeholder="Designed the data pipeline architecture in team of 5 for a new product that scaled from 0 to 100,000 daily active users">
                        </div>
                    </div>
                    <button class="btn btn-xs btn-outline mt-2" onclick="addBulletPoint(this)">+ Add Bullet</button>
                </div>
            `;
  container.insertAdjacentHTML("beforeend", experienceHTML);
}

function addBulletPoint(button) {
  const bulletPoints = button.previousElementSibling;
  const bulletHTML = `
                <div class="bullet-point bullet-item editable-field text-xs relative group" contenteditable="true" data-placeholder="Action verb + achievement/responsibility + quantifiable impact">
                    <button class="btn btn-xs btn-error remove-btn absolute -right-6 top-0 opacity-0 group-hover:opacity-100" onclick="removeElement(this.parentElement)">×</button>
                </div>
            `;
  bulletPoints.insertAdjacentHTML("beforeend", bulletHTML);
}

function addProject() {
  const container = document.getElementById("projects-container");
  const projectHTML = `
                <div class="project-item relative">
                    <button class="btn btn-xs btn-error remove-btn absolute -top-1 -right-1 z-10" onclick="removeElement(this.parentElement)">×</button>
                    <div class="job-header clearfix">
                        <span class="editable-field font-bold" contenteditable="true" data-placeholder="RECOMMENDATION ENGINE"></span>
                        <span class="date-location">
                            <span class="editable-field" contenteditable="true" data-placeholder="Feb 2017"></span>
                        </span>
                    </div>
                    <div class="bullet-points">
                        <div class="bullet-point bullet-item editable-field text-xs" contenteditable="true" data-placeholder="Designed and implemented movie recommendation application in 4-person team using Python in 3-day hackathon">
                        </div>
                        <div class="bullet-point bullet-item editable-field text-xs" contenteditable="true" data-placeholder="Enabled users to be recommended movies based on 50+ data points; awarded most innovative project by Google engineer">
                        </div>
                    </div>
                    <button class="btn btn-xs btn-outline mt-2" onclick="addBulletPoint(this)">+ Add Bullet</button>
                </div>
            `;
  container.insertAdjacentHTML("beforeend", projectHTML);
}

function addActivity() {
  const container = document.getElementById("activities-container");
  const activityHTML = `
                <div class="activity-item relative">
                    <button class="btn btn-xs btn-error remove-btn absolute -top-1 -right-1 z-10" onclick="removeElement(this.parentElement)">×</button>
                    <div class="job-header clearfix">
                        <span class="editable-field font-bold" contenteditable="true" data-placeholder="RESUME WORDED FINANCE SOCIETY"></span>
                        <span class="date-location">
                            <span class="editable-field" contenteditable="true" data-placeholder="Boston, MA"></span>
                        </span>
                    </div>
                    <div class="text-xs mb-1">
                        <span class="editable-field italic" contenteditable="true" data-placeholder="Head of Events"></span>
                        <span class="date-location">
                            <span class="editable-field" contenteditable="true" data-placeholder="Sep 2017 – Present"></span>
                        </span>
                    </div>
                    <div class="bullet-points">
                        <div class="bullet-point bullet-item editable-field text-xs" contenteditable="true" data-placeholder="Founded the first ever Business Series to organize finance training for 500 students">
                        </div>
                        <div class="bullet-point bullet-item editable-field text-xs" contenteditable="true" data-placeholder="Organized and advertised 10+ quarterly networking events with 300+ participants in 3 universities in Boston">
                        </div>
                    </div>
                    <button class="btn btn-xs btn-outline mt-2" onclick="addBulletPoint(this)">+ Add Bullet</button>
                </div>
            `;
  container.insertAdjacentHTML("beforeend", activityHTML);
}

function removeElement(element) {
  element.remove();
  saveData();
}

function generateDocx() {
  saveData();

  // Simulate DOCX generation - In real implementation, this would send data to Python backend
  alert(
    "Resume data collected! In production, this would generate a DOCX file.\n\nData preview:\n" +
      JSON.stringify(resumeData, null, 2).substring(0, 500) +
      "..."
  );

  // Here you would typically send resumeData to your Python backend:
  // fetch('/generate-docx', {
  //     method: 'POST',
  //     headers: { 'Content-Type': 'application/json' },
  //     body: JSON.stringify(resumeData)
  // }).then(response => response.blob())
  //   .then(blob => {
  //       const url = window.URL.createObjectURL(blob);
  //       const a = document.createElement('a');
  //       a.href = url;
  //       a.download = 'resume.docx';
  //       a.click();
  //   });
}

// Initialize on page load
document.addEventListener("DOMContentLoaded", initializeResume);
