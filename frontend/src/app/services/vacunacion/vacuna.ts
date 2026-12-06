import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { VacunaCreate, VacunaModel } from '../../models/vacuna';
import { Observable } from 'rxjs';

@Injectable({ providedIn: 'root' })
export class VacunaService {
  private http = inject(HttpClient);
  private apiUrl = 'http://127.0.0.1:8000/api/vacunas/';

  getAll() : Observable<VacunaModel[]>{
    return this.http.get<VacunaModel[]>(this.apiUrl);
  }

  get(id : number) : Observable<VacunaModel[]>{
    return this.http.get<VacunaModel[]>(`${this.apiUrl}${id}/`);
  }

  create(datos: VacunaCreate) {
    return this.http.post<VacunaModel>(this.apiUrl, datos);
  }

  update(id : number, datos : Partial<VacunaCreate>) : Observable<VacunaCreate[]>{
    return this.http.patch<VacunaCreate[]>(`${this.apiUrl}${id}/`, datos);      
  }
  
  delete(id : number) : Observable<void>{
        return this.http.delete<void>(`${this.apiUrl}${id}/`);
  }
}