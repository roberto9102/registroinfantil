import { ComponentFixture, TestBed } from '@angular/core/testing';
import { LocalidadComponent } from './localidad';

describe('Localidad', () => {
  let component: LocalidadComponent;
  let fixture: ComponentFixture<LocalidadComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [LocalidadComponent],
    }).compileComponents();

    fixture = TestBed.createComponent(LocalidadComponent);
    component = fixture.componentInstance;
    await fixture.whenStable();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
