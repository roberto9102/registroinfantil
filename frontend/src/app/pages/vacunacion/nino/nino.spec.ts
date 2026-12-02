import { ComponentFixture, TestBed } from '@angular/core/testing';
import { Nino } from './nino';

describe('Nino', () => {
  let component: Nino;
  let fixture: ComponentFixture<Nino>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [Nino],
    }).compileComponents();

    fixture = TestBed.createComponent(Nino);
    component = fixture.componentInstance;
    await fixture.whenStable();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
