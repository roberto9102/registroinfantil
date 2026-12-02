import { ComponentFixture, TestBed } from '@angular/core/testing';
import { Personasalud } from './personasalud';

describe('Personasalud', () => {
  let component: Personasalud;
  let fixture: ComponentFixture<Personasalud>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [Personasalud],
    }).compileComponents();

    fixture = TestBed.createComponent(Personasalud);
    component = fixture.componentInstance;
    await fixture.whenStable();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
