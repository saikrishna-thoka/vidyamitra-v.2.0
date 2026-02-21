import { Component, OnInit } from '@angular/core';
import { ApiService } from '../../services/api.service';

@Component({
  selector: 'app-progress',
  template: `
    <div class="progress-container">
      <h1>Learning Progress</h1>
      
      <div class="progress-overview" *ngIf="progress">
        <div class="progress-card">
          <h3>Quizzes</h3>
          <div class="progress-bar">
            <div class="progress-fill" [style.width]="progress.quizzes_completed + '%'"></div>
          </div>
          <p>{{ progress.quizzes_completed }} completed</p>
          <p>Average Score: {{ progress.average_quiz_score }}%</p>
        </div>
        
        <div class="progress-card">
          <h3>Interviews</h3>
          <div class="progress-bar">
            <div class="progress-fill" [style.width]="progress.interviews_completed + '%'"></div>
          </div>
          <p>{{ progress.interviews_completed }} completed</p>
          <p>Average Score: {{ progress.average_interview_score }}%</p>
        </div>
      </div>

      <div class="skills-section" *ngIf="progress?.skills_improved">
        <h2>Skills Improved</h2>
        <ul>
          <li *ngFor="let skill of progress.skills_improved">{{ skill }}</li>
        </ul>
      </div>

      <div class="goals-section" *ngIf="progress?.learning_goals">
        <h2>Learning Goals</h2>
        <ul>
          <li *ngFor="let goal of progress.learning_goals">{{ goal }}</li>
        </ul>
      </div>
    </div>
  `,
  styles: [`
    .progress-container {
      max-width: 1000px;
      margin: 0 auto;
    }
    h1, h2 { color: #333; }
    .progress-overview {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
      gap: 2rem;
      margin-bottom: 2rem;
    }
    .progress-card {
      background: white;
      padding: 2rem;
      border-radius: 8px;
      box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
    }
    .progress-card h3 {
      color: #1976d2;
      margin-bottom: 1rem;
    }
    .progress-bar {
      width: 100%;
      height: 20px;
      background-color: #e0e0e0;
      border-radius: 10px;
      overflow: hidden;
      margin-bottom: 1rem;
    }
    .progress-fill {
      height: 100%;
      background-color: #4caf50;
      transition: width 0.3s ease;
    }
    .skills-section, .goals-section {
      background: white;
      padding: 2rem;
      border-radius: 8px;
      box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
      margin-bottom: 2rem;
    }
    ul {
      list-style: none;
      padding: 0;
    }
    li {
      padding: 0.75rem 0;
      border-bottom: 1px solid #eee;
    }
    li:last-child {
      border-bottom: none;
    }
  `]
})
export class ProgressComponent implements OnInit {
  progress: any;

  constructor(private apiService: ApiService) {}

  ngOnInit(): void {
    this.loadProgress();
  }

  loadProgress(): void {
    this.apiService.getUserProgress().subscribe({
      next: (progress: any) => {
        this.progress = progress;
      },
      error: (err: any) => {
        console.error('Error loading progress:', err);
      }
    });
  }
}
