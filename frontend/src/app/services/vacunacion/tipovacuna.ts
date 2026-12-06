import { Service } from '@angular/core';
import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { TipovacunaModel,TipovacunaCreate } from '../../models/tipovacuna';
import { Observable } from 'rxjs';
@Injectable({
    providedIn: "root"
})
export class TipovacunaService {
    private http = inject(HttpClient)
    private apiUrl = 'http://127.0.0.1:8000/api/tipovacunas/';
    
        getAll() : Observable<TipovacunaModel[]>{
            return this.http.get<TipovacunaModel[]>(this.apiUrl);
        }
    
        get(id : number) : Observable<TipovacunaModel[]>{
            return this.http.get<TipovacunaModel[]>(`${this.apiUrl}${id}/`);
        }
    
        create (datos : TipovacunaCreate) : Observable<TipovacunaCreate[]>{
            return this.http.post<TipovacunaCreate[]>(this.apiUrl, datos);
        }
    
        update(id : number, datos : Partial<TipovacunaCreate>) : Observable<TipovacunaCreate[]>{
            return this.http.patch<TipovacunaCreate[]>(`${this.apiUrl}${id}/`, datos);
        }
    
        delete(id : number) : Observable<void>{
            return this.http.delete<void>(`${this.apiUrl}${id}/`);
        }
}
