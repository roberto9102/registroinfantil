import { HttpClient } from '@angular/common/http';
import { Injectable, Service, inject } from '@angular/core';
import { LocalidadModel, LocalidadCreate } from '../../models/localidad';
import { Observable } from 'rxjs';

@Injectable({ providedIn: 'root' })
export class LocalidadService {
    private http = inject(HttpClient)
    private apiUrl = 'http://127.0.0.1:8000/api/localidades/';

    getAll(): Observable<LocalidadModel[]>  {
            return this.http.get<LocalidadModel[]>(this.apiUrl);
    }

    get(id : number): Observable<LocalidadModel>  {
            return this.http.get<LocalidadModel>(`${this.apiUrl}${id}/`);
    }

    Create(datos : LocalidadCreate): Observable<LocalidadModel>  {
            return this.http.post<LocalidadModel>(this.apiUrl, datos);
    }

    Update(id : number, datos : Partial<LocalidadCreate>): Observable<LocalidadModel>  {
            return this.http.post<LocalidadModel>(`${this.apiUrl}${id}/`, datos);
    }
    
    Delete(id : number): Observable<void>  {
            return this.http.delete<void>(`${this.apiUrl}${id}/`);
    }
}
