// src/app/services/madre.service.ts
import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { MadreModel , MadreCreate } from '../../models/madre';

@Injectable({
  providedIn: 'root'
})
export class MadreService {

  private http = inject(HttpClient);
  private apiUrl = 'http://127.0.0.1:8000/api/madres/';

  getAll(): Observable<MadreModel[]> {
    return this.http.get<MadreModel[]>(this.apiUrl);
  }

  get(id: number): Observable<MadreModel> {
    return this.http.get<MadreModel>(`${this.apiUrl}${id}/`);
  }

  create(datos: MadreCreate): Observable<MadreModel> {
    return this.http.post<MadreModel>(this.apiUrl, datos);
  }

  // Partial<MadreCreate> permite enviar PATCH
  update(id: number, datos: Partial<MadreCreate>): Observable<MadreModel> {
    return this.http.patch<MadreModel>(`${this.apiUrl}${id}/`, datos);
  }

  delete(id: number): Observable<void> {
    return this.http.delete<void>(`${this.apiUrl}${id}/`);
  }
}