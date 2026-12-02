import { TestBed } from '@angular/core/testing';
import { PersonalsaludService } from './personalsalud';

describe('Personalsalud', () => {
  let service: PersonalsaludService;

  beforeEach(() => {
    TestBed.configureTestingModule({});
    service = TestBed.inject(PersonalsaludService);
  });

  it('should be created', () => {
    expect(service).toBeTruthy();
  });
});
