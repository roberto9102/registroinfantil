import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { UsuarioModel, UsuarioCreate } from '../../models/usuario';
import { Observable } from 'rxjs';

@Injectable({
    providedIn: 'root'
})
export class Usuario {
  private http = inject(HttpClient);
  private apiUrl = 'http://127.0.0.1:8000/api/usuarios/';

  getAll() : Observable<UsuarioModel[]>{
    return this.http.get<UsuarioModel[]>(this.apiUrl);
  }

  get(id : number) : Observable<UsuarioModel[]>{
    return this.http.get<UsuarioModel[]>(`${this.apiUrl}${id}/`);
  }

  create(datos: UsuarioCreate) {
    return this.http.post<UsuarioModel>(this.apiUrl, datos);
  }

  update(id : number, datos : Partial<UsuarioCreate>) : Observable<UsuarioCreate[]>{
    return this.http.patch<UsuarioCreate[]>(`${this.apiUrl}${id}/`, datos);      
  }
  
  delete(id : number) : Observable<void>{
        return this.http.delete<void>(`${this.apiUrl}${id}/`);
  }
}
