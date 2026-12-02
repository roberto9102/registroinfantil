
export interface MadreModel {
  id: number;
  nombre: string;
  cui: string;
  fecha_nacimiento: string; 
  telefono?: string | null; 
  localidad: number;       
  localidad_nombre?: string;
}

export interface MadreCreate {
  nombre: string;
  cui: string;
  fecha_nacimiento: string;
  telefono?: string | null;
  localidad: number;
}