export interface UsuarioModel {
  id: number;
  username: string;
  rol: string;
  personal: string; 
  madre: string;    
  activo : boolean;
  fecha_creacion : string;
}

export interface UsuarioCreate {
  username: string;
  password: string;
  rol: string;
  personal?: string | null;
  madre?: string | null;
  activo : boolean;
}