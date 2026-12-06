import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { NinoModel,NinoCreate } from '../../models/nino';

@Injectable({
    providedIn: 'root'
})
export class NinoService {
    private http = inject(HttpClient);
    private apiUrl = 'http://127.0.0.1:8000/api/ninos/';

    getAll() : Observable<NinoModel[]>{
        return this.http.get<NinoModel[]>(this.apiUrl);
    }

    get(id : number) : Observable<NinoModel[]>{
        return this.http.get<NinoModel[]>(`${this.apiUrl}${id}/`);
    }

    create (datos : NinoCreate) : Observable<NinoCreate[]>{
        return this.http.post<NinoCreate[]>(this.apiUrl, datos);
    }

    update(id : number, datos : Partial<NinoCreate>) : Observable<NinoCreate[]>{
        return this.http.patch<NinoCreate[]>(`${this.apiUrl}${id}/`, datos);
    }

    delete(id : number) : Observable<void>{
        return this.http.delete<void>(`${this.apiUrl}${id}/`);
    }
}
