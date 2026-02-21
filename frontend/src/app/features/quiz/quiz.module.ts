import { NgModule } from '@angular/core';
import { SharedModule } from '../../shared/shared.module';
import { QuizRoutingModule } from './quiz-routing.module';
import { QuizComponent } from './quiz.component';

@NgModule({
  declarations: [QuizComponent],
  imports: [SharedModule, QuizRoutingModule]
})
export class QuizModule { }
