import { Component } from '@angular/core';
import { ApiService } from '../../services/api.service';

@Component({
  selector: 'app-resume',
  template: `
    <div class="resume-container">
      <h1>Resume Management</h1>
      
      <div class="upload-section">
        <h2>Upload Your Resume</h2>
        <div class="upload-area" (drop)="onDrop($event)" (dragover)="onDragOver($event)">
          <input 
            type="file" 
            #fileInput 
            (change)="onFileSelected($event)" 
            accept=".pdf,.txt"
            style="display: none"
          />
          <button (click)="fileInput.click()">Choose File</button>
          <p>or drag and drop here (PDF or TXT)</p>
          <p *ngIf="uploadProgress" class="progress">{{ uploadProgress }}%</p>
        </div>
        <button (click)="uploadResume()" *ngIf="selectedFile" [disabled]="uploading" class="btn-primary">
          {{ uploading ? 'Uploading...' : 'Upload' }}
        </button>
      </div>

      <div class="resumes-list">
        <h2>Your Resumes</h2>
        <div class="resume-item" *ngFor="let resume of resumes">
          <div class="resume-header">
            <h3>{{ resume.filename }}</h3>
            <span class="date">{{ resume.created_at | date }}</span>
          </div>
          <div class="resume-analysis" *ngIf="resume.analysis">
            <h4>AI Analysis</h4>
            <div class="analysis-section">
              <strong>Strengths:</strong>
              <ul>
                <li *ngFor="let strength of resume.strengths">{{ strength }}</li>
              </ul>
            </div>
            <div class="analysis-section">
              <strong>Skill Gaps:</strong>
              <ul>
                <li *ngFor="let gap of resume.skill_gaps">{{ gap }}</li>
              </ul>
            </div>
            <div class="analysis-section">
              <strong>Recommended Roles:</strong>
              <ul>
                <li *ngFor="let role of resume.recommended_roles">{{ role }}</li>
              </ul>
            </div>
          </div>
          <button (click)="deleteResume(resume.id)" class="btn-danger">Delete</button>
        </div>
      </div>
    </div>
  `,
  styles: [`
    .resume-container {
      max-width: 1000px;
      margin: 0 auto;
    }
    h1, h2 { color: #333; }
    .upload-section {
      background: white;
      padding: 2rem;
      border-radius: 8px;
      margin-bottom: 2rem;
      box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
    }
    .upload-area {
      border: 2px dashed #1976d2;
      border-radius: 8px;
      padding: 2rem;
      text-align: center;
      margin: 1rem 0;
      background-color: #f5f5f5;
    }
    .upload-area button {
      background-color: #1976d2;
      color: white;
      padding: 0.75rem 1.5rem;
      border: none;
      border-radius: 4px;
      cursor: pointer;
    }
    .progress { color: #1976d2; font-weight: bold; }
    .btn-primary {
      background-color: #1976d2;
      color: white;
      padding: 0.75rem 1.5rem;
      border: none;
      border-radius: 4px;
      cursor: pointer;
      margin-top: 1rem;
    }
    .btn-danger {
      background-color: #ff5252;
      color: white;
      padding: 0.5rem 1rem;
      border: none;
      border-radius: 4px;
      cursor: pointer;
    }
    .resumes-list {
      background: white;
      padding: 2rem;
      border-radius: 8px;
      box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
    }
    .resume-item {
      border: 1px solid #ddd;
      padding: 1.5rem;
      margin-bottom: 1rem;
      border-radius: 4px;
    }
    .resume-header {
      display: flex;
      justify-content: space-between;
      margin-bottom: 1rem;
    }
    .resume-header h3 { margin: 0; }
    .date { color: #999; font-size: 0.875rem; }
    .resume-analysis { margin: 1rem 0; }
    .analysis-section {
      margin-bottom: 0.5rem;
      padding-left: 1rem;
    }
  `]
})
export class ResumeComponent {
  selectedFile: File | null = null;
  uploading = false;
  uploadProgress = 0;
  resumes: any[] = [];

  constructor(private apiService: ApiService) {
    this.loadResumes();
  }

  onFileSelected(event: any): void {
    this.selectedFile = event.target.files[0];
  }

  onDragOver(event: DragEvent): void {
    event.preventDefault();
    event.stopPropagation();
  }

  onDrop(event: DragEvent): void {
    event.preventDefault();
    event.stopPropagation();
    const files = event.dataTransfer?.files;
    if (files && files.length > 0) {
      this.selectedFile = files[0];
    }
  }

  uploadResume(): void {
    if (!this.selectedFile) return;
    
    this.uploading = true;
    this.apiService.uploadResume(this.selectedFile).subscribe({
      next: () => {
        this.uploading = false;
        this.selectedFile = null;
        this.loadResumes();
      },
      error: (err) => {
        this.uploading = false;
        alert('Upload failed: ' + err.error?.detail);
      }
    });
  }

  loadResumes(): void {
    this.apiService.listResumes().subscribe({
      next: (resumes: any) => {
        this.resumes = resumes;
      },
      error: (err: any) => {
        console.error('Error loading resumes:', err);
      }
    });
  }

  deleteResume(resumeId: number): void {
    if (confirm('Are you sure you want to delete this resume?')) {
      this.apiService.deleteResume(resumeId).subscribe({
        next: () => {
          this.loadResumes();
        },
        error: (err: any) => {
          alert('Delete failed');
        }
      });
    }
  }
}
