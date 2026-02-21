import { Component } from '@angular/core';
import { FormBuilder, FormGroup, Validators } from '@angular/forms';
import { ApiService } from '../../services/api.service';

@Component({
  selector: 'app-interview',
  template: `
    <div class="interview-container">
      <h1>Mock Interview</h1>
      
      <div class="interview-start">
        <h2>Start a Mock Interview</h2>
        <form [formGroup]="interviewForm" (ngSubmit)="startInterview()">
          <div class="form-group">
            <label>Position:</label>
            <input type="text" formControlName="position" placeholder="e.g., Senior Developer" />
          </div>
          <div class="form-group">
            <label>Interview Type:</label>
            <select formControlName="interview_type">
              <option value="technical">Technical</option>
              <option value="hr">HR</option>
              <option value="behavioral">Behavioral</option>
            </select>
          </div>
          <button type="submit" [disabled]="starting">
            {{ starting ? 'Starting...' : 'Start Interview' }}
          </button>
        </form>
      </div>

      <div class="interviews-list">
        <h2>Your Interviews</h2>
        <div class="interview-item" *ngFor="let interview of interviews">
          <div class="interview-header">
            <h3>{{ interview.position }} ({{ interview.interview_type | titlecase }})</h3>
            <span class="status" [class.completed]="interview.is_completed">
              {{ interview.is_completed ? 'Completed' : 'In Progress' }}
            </span>
          </div>
          <p *ngIf="interview.score">Score: {{ interview.score }}%</p>
          <p>Date: {{ interview.created_at | date }}</p>
          <div class="interview-actions">
            <button *ngIf="!interview.is_completed" (click)="resumeInterview(interview.id)" class="btn-primary">Continue</button>
            <button (click)="viewDetails(interview.id)" class="btn-secondary">View Details</button>
          </div>
        </div>
      </div>
    </div>
  `,
  styles: [`
    .interview-container {
      max-width: 1000px;
      margin: 0 auto;
    }
    h1, h2 { color: #333; }
    .interview-start {
      background: white;
      padding: 2rem;
      border-radius: 8px;
      margin-bottom: 2rem;
      box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
    }
    .form-group {
      margin-bottom: 1rem;
    }
    label {
      display: block;
      margin-bottom: 0.5rem;
      font-weight: 500;
    }
    input, select {
      width: 100%;
      padding: 0.75rem;
      border: 1px solid #ddd;
      border-radius: 4px;
    }
    button {
      padding: 0.75rem 1.5rem;
      background-color: #1976d2;
      color: white;
      border: none;
      border-radius: 4px;
      cursor: pointer;
    }
    .interviews-list {
      background: white;
      padding: 2rem;
      border-radius: 8px;
      box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
    }
    .interview-item {
      border: 1px solid #ddd;
      padding: 1.5rem;
      margin-bottom: 1rem;
      border-radius: 4px;
    }
    .interview-header {
      display: flex;
      justify-content: space-between;
      margin-bottom: 1rem;
    }
    .status {
      padding: 0.25rem 0.75rem;
      background-color: #fff3cd;
      border-radius: 4px;
      font-size: 0.875rem;
    }
    .status.completed {
      background-color: #d4edda;
    }
    .interview-actions {
      display: flex;
      gap: 0.5rem;
    }
    .btn-secondary {
      background-color: #666;
    }
  `]
})
export class InterviewComponent {
  interviewForm: FormGroup;
  starting = false;
  interviews: any[] = [];

  constructor(private fb: FormBuilder, private apiService: ApiService) {
    this.interviewForm = this.fb.group({
      position: ['', Validators.required],
      interview_type: ['technical']
    });
    this.loadInterviews();
  }

  startInterview(): void {
    if (this.interviewForm.invalid) return;
    
    this.starting = true;
    const { position, interview_type } = this.interviewForm.value;
    
    this.apiService.startInterview(position, interview_type).subscribe({
      next: () => {
        this.starting = false;
        this.interviewForm.reset({ interview_type: 'technical' });
        this.loadInterviews();
      },
      error: (err: any) => {
        this.starting = false;
        alert('Failed to start interview');
      }
    });
  }

  resumeInterview(interviewId: number): void {
    alert('Interview interface would open here');
  }

  viewDetails(interviewId: number): void {
    alert('Interview details would open here');
  }

  loadInterviews(): void {
    this.apiService.listInterviews().subscribe({
      next: (interviews: any) => {
        this.interviews = interviews;
      }
    });
  }
}
