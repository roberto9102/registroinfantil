import { ComponentFixture, TestBed } from '@angular/core/testing';
import { Tipovacuna } from './tipovacuna';

describe('Tipovacuna', () => {
  let component: Tipovacuna;
  let fixture: ComponentFixture<Tipovacuna>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [Tipovacuna],
    }).compileComponents();

    fixture = TestBed.createComponent(Tipovacuna);
    component = fixture.componentInstance;
    await fixture.whenStable();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
