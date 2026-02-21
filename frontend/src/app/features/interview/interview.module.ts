import { NgModule } from '@angular/core';
import { SharedModule } from '../../shared/shared.module';
import { InterviewRoutingModule } from './interview-routing.module';
import { InterviewComponent } from './interview.component';

@NgModule({
  declarations: [InterviewComponent],
  imports: [SharedModule, InterviewRoutingModule]
})
export class InterviewModule { }
