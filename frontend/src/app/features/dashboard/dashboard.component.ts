import { Component, OnInit } from '@angular/core';
import { ApiService } from '../../services/api.service';

@Component({
  selector: 'app-dashboard',
  template: `
    <div class="dashboard">
      <h1>Welcome to VidyāMitra</h1>
      <div class="stats-grid">
        <div class="stat-card" *ngIf="dashboardStats">
          <h3>Resumes Uploaded</h3>
          <p class="stat-number">{{ dashboardStats.resumes_uploaded }}</p>
        </div>
        <div class="stat-card" *ngIf="dashboardStats">
          <h3>Quizzes Completed</h3>
          <p class="stat-number">{{ dashboardStats.quizzes.completed }}/{{ dashboardStats.quizzes.total }}</p>
          <p class="stat-label">Avg Score: {{ dashboardStats.quizzes.average_score }}%</p>
        </div>
        <div class="stat-card" *ngIf="dashboardStats">
          <h3>Interviews Completed</h3>
          <p class="stat-number">{{ dashboardStats.interviews.completed }}/{{ dashboardStats.interviews.total }}</p>
          <p class="stat-label">Avg Score: {{ dashboardStats.interviews.average_score }}%</p>
        </div>
      </div>
      
      <div class="quick-actions">
        <h2>Quick Actions</h2>
        <div class="action-buttons">
          <a routerLink="/resume" class="btn btn-primary">Upload Resume</a>
          <a routerLink="/quiz" class="btn btn-primary">Take Quiz</a>
          <a routerLink="/interview" class="btn btn-primary">Mock Interview</a>
          <a routerLink="/progress" class="btn btn-primary">View Progress</a>
        </div>
      </div>
    </div>
  `,
  styles: [`
    .dashboard {
      max-width: 1200px;
      margin: 0 auto;
    }
    h1 {
      color: #333;
      margin-bottom: 2rem;
    }
    .stats-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
      gap: 1.5rem;
      margin-bottom: 2rem;
    }
    .stat-card {
      background: white;
      padding: 1.5rem;
      border-radius: 8px;
      box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
    }
    .stat-card h3 {
      color: #666;
      margin-bottom: 1rem;
    }
    .stat-number {
      font-size: 2rem;
      font-weight: bold;
      color: #1976d2;
    }
    .stat-label {
      color: #999;
      font-size: 0.875rem;
      margin-top: 0.5rem;
    }
    .quick-actions {
      background: white;
      padding: 2rem;
      border-radius: 8px;
      box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
    }
    .quick-actions h2 {
      color: #333;
      margin-bottom: 1.5rem;
    }
    .action-buttons {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
      gap: 1rem;
    }
    .btn {
      padding: 1rem;
      text-align: center;
      text-decoration: none;
      border-radius: 4px;
      font-weight: 500;
    }
    .btn-primary {
      background-color: #1976d2;
      color: white;
    }
    .btn-primary:hover {
      background-color: #1565c0;
    }
  `]
})
export class DashboardComponent implements OnInit {
  dashboardStats: any;

  constructor(private apiService: ApiService) {}

  ngOnInit(): void {
    this.loadDashboardStats();
  }

  loadDashboardStats(): void {
    this.apiService.getDashboardStats().subscribe({
      next: (stats: any) => {
        this.dashboardStats = stats;
      },
      error: (err: any) => {
        console.error('Error loading dashboard stats:', err);
      }
    });
  }
}
