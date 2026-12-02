import { TestBed } from '@angular/core/testing';
import { TipovacunaService } from './tipovacuna';

describe('Tipovacuna', () => {
  let service: TipovacunaService;

  beforeEach(() => {
    TestBed.configureTestingModule({});
    service = TestBed.inject(TipovacunaService);
  });

  it('should be created', () => {
    expect(service).toBeTruthy();
  });
});
