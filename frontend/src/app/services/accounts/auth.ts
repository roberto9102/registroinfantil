import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { signal } from '@angular/core';
import { Observable, tap } from 'rxjs';
import { Rol } from '../../models/usuario';

@Injectable({
  providedIn: 'root'
})
export class AuthService {
    
    constructor(private http: HttpClient) {}
    
    perfil = signal<PerfilUsuario | null>(null);

    obtenerPerfil(): Observable<PerfilUsuario> {
        return this.http.get<PerfilUsuario>(
            'http://127.0.0.1:8000/api/me/'
        ).pipe(
            tap(data => this.perfil.set(data))
        );
    }

    login(username: string, password: string) {
    return this.http.post<TokenPair>(
        'http://127.0.0.1:8000/api/token/',
        {
            username,
            password
        }
    );
}
    guardarTokens(tokens: TokenPair) {
    sessionStorage.setItem('access', tokens.access);
    sessionStorage.setItem('refresh', tokens.refresh);
    }

    obtenerAccess(): string | null {
    return sessionStorage.getItem('access');
    }

    logout() {
    sessionStorage.removeItem('access');
    sessionStorage.removeItem('refresh');
    this.perfil.set(null);
    }
}

export interface TokenPair {
  access: string;
  refresh: string;
}

export interface PerfilUsuario {
  id: number;
  username: string;
  rol: Rol
  personal_id: number | null;
  personal_localidad_id: number | null;
  madre_id: number | null;
}
