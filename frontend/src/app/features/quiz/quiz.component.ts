import { Component } from '@angular/core';
import { FormBuilder, FormGroup, Validators } from '@angular/forms';
import { ApiService } from '../../services/api.service';

@Component({
  selector: 'app-quiz',
  template: `
    <div class="quiz-container">
      <h1>Quiz Platform</h1>
      
      <div class="quiz-generator">
        <h2>Generate New Quiz</h2>
        <form [formGroup]="quizForm" (ngSubmit)="generateQuiz()">
          <div class="form-group">
            <label>Topic:</label>
            <input type="text" formControlName="topic" placeholder="e.g., Python, JavaScript, AWS" />
          </div>
          <div class="form-group">
            <label>Number of Questions:</label>
            <input type="number" formControlName="num_questions" min="1" max="20" />
          </div>
          <div class="form-group">
            <label>Difficulty:</label>
            <select formControlName="difficulty">
              <option value="easy">Easy</option>
              <option value="medium">Medium</option>
              <option value="hard">Hard</option>
            </select>
          </div>
          <button type="submit" [disabled]="generating">
            {{ generating ? 'Generating...' : 'Generate Quiz' }}
          </button>
        </form>
      </div>

      <div class="quizzes-list">
        <h2>Your Quizzes</h2>
        <div class="quiz-item" *ngFor="let quiz of quizzes">
          <div class="quiz-header">
            <h3>{{ quiz.title }}</h3>
            <span class="status" [class.completed]="quiz.is_completed">
              {{ quiz.is_completed ? 'Completed' : 'Pending' }}
            </span>
          </div>
          <p>Questions: {{ quiz.questions.length }}</p>
          <p *ngIf="quiz.score">Score: {{ quiz.score }}%</p>
          <div class="quiz-actions">
            <button *ngIf="!quiz.is_completed" (click)="takeQuiz(quiz.id)" class="btn-primary">Take Quiz</button>
            <button (click)="viewResults(quiz.id)" class="btn-secondary">View Results</button>
            <button (click)="deleteQuiz(quiz.id)" class="btn-danger">Delete</button>
          </div>
        </div>
      </div>
    </div>
  `,
  styles: [`
    .quiz-container {
      max-width: 1000px;
      margin: 0 auto;
    }
    h1, h2 { color: #333; }
    .quiz-generator {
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
    .quizzes-list {
      background: white;
      padding: 2rem;
      border-radius: 8px;
      box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
    }
    .quiz-item {
      border: 1px solid #ddd;
      padding: 1.5rem;
      margin-bottom: 1rem;
      border-radius: 4px;
    }
    .quiz-header {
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
    .quiz-actions {
      display: flex;
      gap: 0.5rem;
    }
    .btn-secondary {
      background-color: #666;
    }
    .btn-danger {
      background-color: #ff5252;
    }
  `]
})
export class QuizComponent {
  quizForm: FormGroup;
  generating = false;
  quizzes: any[] = [];

  constructor(private fb: FormBuilder, private apiService: ApiService) {
    this.quizForm = this.fb.group({
      topic: ['', Validators.required],
      num_questions: [5, [Validators.required, Validators.min(1), Validators.max(20)]],
      difficulty: ['medium']
    });
    this.loadQuizzes();
  }

  generateQuiz(): void {
    if (this.quizForm.invalid) return;
    
    this.generating = true;
    const { topic, num_questions, difficulty } = this.quizForm.value;
    
    this.apiService.generateQuiz(topic, num_questions, difficulty).subscribe({
      next: () => {
        this.generating = false;
        this.quizForm.reset({ num_questions: 5, difficulty: 'medium' });
        this.loadQuizzes();
      },
      error: (err) => {
        this.generating = false;
        alert('Failed to generate quiz');
      }
    });
  }

  takeQuiz(quizId: number): void {
    alert('Quiz interface would open here');
  }

  viewResults(quizId: number): void {
    alert('Results view would open here');
  }

  deleteQuiz(quizId: number): void {
    if (confirm('Delete this quiz?')) {
      this.apiService.deleteQuiz(quizId).subscribe({
        next: () => {
          this.loadQuizzes();
        }
      });
    }
  }

  loadQuizzes(): void {
    this.apiService.listQuizzes().subscribe({
      next: (quizzes: any) => {
        this.quizzes = quizzes;
      }
    });
  }
}
