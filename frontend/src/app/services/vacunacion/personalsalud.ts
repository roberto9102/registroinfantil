import { inject, Injectable, Service } from '@angular/core';
import { Observable } from 'rxjs';
import { PersonalsaludCreate, PersonalsaludModel } from '../../models/personalsalud';
import { HttpClient } from '@angular/common/http';

@Injectable({
    providedIn: 'root'
})
export class PersonalsaludService {
private http = inject(HttpClient)
private apiUrl = 'http://127.0.0.1:8000/api/personalsalud/';

    getAll(): Observable<PersonalsaludModel[]>{
        return this.http.get<PersonalsaludModel[]>(this.apiUrl)
    }

    get(id : number): Observable<PersonalsaludModel[]>{
        return this.http.get<PersonalsaludModel[]>(`${this.apiUrl}${id}/`)
    }

    create(datos : PersonalsaludCreate): Observable<PersonalsaludCreate[]>{
        return this.http.post<PersonalsaludCreate[]>(this.apiUrl, datos)
    }

    update(id: number,datos : Partial<PersonalsaludCreate>): Observable<PersonalsaludCreate[]>{
        return this.http.patch<PersonalsaludCreate[]>(`${this.apiUrl}${id}/`, datos)
    }

    delete(id : number): Observable<void>{
        return this.http.delete<void>(`${this.apiUrl}${id}/`)
    }
}
