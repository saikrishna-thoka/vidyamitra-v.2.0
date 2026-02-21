import { Component } from '@angular/core';
import { Router } from '@angular/router';
import { ApiService } from './services/api.service';

@Component({
  selector: 'app-root',
  template: `
    <div class="app-container">
      <nav class="navbar">
        <div class="navbar-brand">VidyāMitra</div>
        <div class="navbar-menu">
          <a routerLink="/dashboard" routerLinkActive="active">Dashboard</a>
          <a routerLink="/resume" routerLinkActive="active">Resume</a>
          <a routerLink="/quiz" routerLinkActive="active">Quiz</a>
          <a routerLink="/interview" routerLinkActive="active">Interview</a>
          <a routerLink="/progress" routerLinkActive="active">Progress</a>
          <button (click)="logout()">Logout</button>
        </div>
      </nav>
      <main class="main-content">
        <router-outlet></router-outlet>
      </main>
    </div>
  `,
  styles: [`
    .app-container {
      display: flex;
      flex-direction: column;
      min-height: 100vh;
    }
    .navbar {
      background-color: #1976d2;
      color: white;
      padding: 1rem 2rem;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
    .navbar-brand {
      font-size: 1.5rem;
      font-weight: bold;
    }
    .navbar-menu {
      display: flex;
      gap: 1.5rem;
      align-items: center;
    }
    .navbar-menu a {
      color: white;
      text-decoration: none;
      padding: 0.5rem 1rem;
    }
    .navbar-menu a.active {
      background-color: rgba(255, 255, 255, 0.2);
      border-radius: 4px;
    }
    .navbar-menu button {
      background-color: #ff5722;
      color: white;
      border: none;
      padding: 0.5rem 1rem;
      border-radius: 4px;
      cursor: pointer;
    }
    .main-content {
      flex: 1;
      padding: 2rem;
      background-color: #f5f5f5;
    }
  `]
})
export class AppComponent {
  constructor(private apiService: ApiService, private router: Router) {}

  logout(): void {
    this.apiService.clearToken();
    this.router.navigate(['/login']);
  }
}
