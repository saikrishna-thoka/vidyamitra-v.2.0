import { NgModule } from '@angular/core';
import { RouterModule, Routes } from '@angular/router';
import { AuthGuard } from './core/guards/auth.guard';

const routes: Routes = [
  {
    path: '',
    redirectTo: 'dashboard',
    pathMatch: 'full'
  },
  {
    path: 'auth',
    loadChildren: () => import('./features/auth/auth.module').then(m => m.AuthModule)
  },
  {
    path: 'login',
    redirectTo: 'auth/login',
    pathMatch: 'full'
  },
  {
    path: 'register',
    redirectTo: 'auth/register',
    pathMatch: 'full'
  },
  {
    path: 'dashboard',
    canActivate: [AuthGuard],
    loadChildren: () => import('./features/dashboard/dashboard.module').then(m => m.DashboardModule)
  },
  {
    path: 'resume',
    canActivate: [AuthGuard],
    loadChildren: () => import('./features/resume/resume.module').then(m => m.ResumeModule)
  },
  {
    path: 'quiz',
    canActivate: [AuthGuard],
    loadChildren: () => import('./features/quiz/quiz.module').then(m => m.QuizModule)
  },
  {
    path: 'interview',
    canActivate: [AuthGuard],
    loadChildren: () => import('./features/interview/interview.module').then(m => m.InterviewModule)
  },
  {
    path: 'progress',
    canActivate: [AuthGuard],
    loadChildren: () => import('./features/progress/progress.module').then(m => m.ProgressModule)
  }
];

@NgModule({
  imports: [RouterModule.forRoot(routes)],
  exports: [RouterModule]
})
export class AppRoutingModule { }
