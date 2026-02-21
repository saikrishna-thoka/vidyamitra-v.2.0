import { Injectable } from '@angular/core';
import { HttpClient, HttpHeaders } from '@angular/common/http';
import { Observable } from 'rxjs';
import { environment } from '../../environments/environment';

@Injectable({
  providedIn: 'root'
})
export class ApiService {
  private baseUrl = environment.apiUrl;
  private token: string | null = null;

  constructor(private http: HttpClient) {
    this.token = localStorage.getItem('access_token');
  }

  /**
   * Get authorization headers with bearer token
   */
  private getHeaders(): HttpHeaders {
    let headers = new HttpHeaders({
      'Content-Type': 'application/json'
    });

    if (this.token) {
      headers = headers.set('Authorization', `Bearer ${this.token}`);
    }

    return headers;
  }

  /**
   * Set authentication token
   */
  setToken(token: string): void {
    this.token = token;
    localStorage.setItem('access_token', token);
  }

  /**
   * Clear authentication token
   */
  clearToken(): void {
    this.token = null;
    localStorage.removeItem('access_token');
  }

  /**
   * Get current token
   */
  getToken(): string | null {
    return this.token;
  }

  /**
   * Check if user is authenticated
   */
  isAuthenticated(): boolean {
    return !!this.token;
  }

  // ==================== Auth Endpoints ====================
  register(data: any): Observable<any> {
    return this.http.post(`${this.baseUrl}/auth/register`, data);
  }

  login(email: string, password: string): Observable<any> {
    return this.http.post(`${this.baseUrl}/auth/login`, { email, password });
  }

  getCurrentUser(): Observable<any> {
    return this.http.get(`${this.baseUrl}/auth/me`, {
      headers: this.getHeaders()
    });
  }

  // ==================== Resume Endpoints ====================
  uploadResume(file: File): Observable<any> {
    const formData = new FormData();
    formData.append('file', file);

    let headers = new HttpHeaders();
    if (this.token) {
      headers = headers.set('Authorization', `Bearer ${this.token}`);
    }

    return this.http.post(`${this.baseUrl}/resume/upload`, formData, {
      headers: headers
    });
  }

  listResumes(): Observable<any[]> {
    return this.http.get<any[]>(`${this.baseUrl}/resume/list`, {
      headers: this.getHeaders()
    });
  }

  getResume(resumeId: number): Observable<any> {
    return this.http.get(`${this.baseUrl}/resume/${resumeId}`, {
      headers: this.getHeaders()
    });
  }

  deleteResume(resumeId: number): Observable<any> {
    return this.http.delete(`${this.baseUrl}/resume/${resumeId}`, {
      headers: this.getHeaders()
    });
  }

  // ==================== Career Endpoints ====================
  evaluateSkillGap(targetRole: string): Observable<any> {
    return this.http.post(`${this.baseUrl}/career/skill-gap`, { target_role: targetRole }, {
      headers: this.getHeaders()
    });
  }

  generateLearningPlan(resumeId: number, targetRole: string): Observable<any> {
    return this.http.post(`${this.baseUrl}/career/learning-plan`,
      { resume_id: resumeId, target_role: targetRole },
      { headers: this.getHeaders() }
    );
  }

  // ==================== Quiz Endpoints ====================
  generateQuiz(topic: string, numQuestions: number = 5, difficulty: string = 'medium'): Observable<any> {
    return this.http.post(`${this.baseUrl}/quiz/generate`,
      { topic, num_questions: numQuestions, difficulty },
      { headers: this.getHeaders() }
    );
  }

  listQuizzes(): Observable<any[]> {
    return this.http.get<any[]>(`${this.baseUrl}/quiz/list`, {
      headers: this.getHeaders()
    });
  }

  getQuiz(quizId: number): Observable<any> {
    return this.http.get(`${this.baseUrl}/quiz/${quizId}`, {
      headers: this.getHeaders()
    });
  }

  submitQuiz(quizId: number, userAnswers: any): Observable<any> {
    return this.http.post(`${this.baseUrl}/quiz/${quizId}/submit`,
      { user_answers: userAnswers },
      { headers: this.getHeaders() }
    );
  }

  deleteQuiz(quizId: number): Observable<any> {
    return this.http.delete(`${this.baseUrl}/quiz/${quizId}`, {
      headers: this.getHeaders()
    });
  }

  // ==================== Interview Endpoints ====================
  startInterview(position: string, interviewType: string = 'technical'): Observable<any> {
    return this.http.post(`${this.baseUrl}/interview/start`,
      { position, interview_type: interviewType },
      { headers: this.getHeaders() }
    );
  }

  getNextQuestion(interviewId: number): Observable<any> {
    return this.http.get(`${this.baseUrl}/interview/${interviewId}/next-question`, {
      headers: this.getHeaders()
    });
  }

  submitAnswer(interviewId: number, questionId: string, answer: string): Observable<any> {
    return this.http.post(`${this.baseUrl}/interview/${interviewId}/answer`,
      { question_id: questionId, answer },
      { headers: this.getHeaders() }
    );
  }

  submitInterview(interviewId: number): Observable<any> {
    return this.http.post(`${this.baseUrl}/interview/${interviewId}/submit`, {}, {
      headers: this.getHeaders()
    });
  }

  listInterviews(): Observable<any[]> {
    return this.http.get<any[]>(`${this.baseUrl}/interview/list`, {
      headers: this.getHeaders()
    });
  }

  getInterview(interviewId: number): Observable<any> {
    return this.http.get(`${this.baseUrl}/interview/${interviewId}`, {
      headers: this.getHeaders()
    });
  }

  // ==================== Progress Endpoints ====================
  getUserProgress(): Observable<any> {
    return this.http.get(`${this.baseUrl}/progress/me`, {
      headers: this.getHeaders()
    });
  }

  getDashboardStats(): Observable<any> {
    return this.http.get(`${this.baseUrl}/progress/dashboard`, {
      headers: this.getHeaders()
    });
  }
}
