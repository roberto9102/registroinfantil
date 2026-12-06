export interface NinoModel {
    id : number;
    nombre : string;
    apellido : string;    
    cui? : string;
    fecha_nacimiento : string;
    sexo : string;
    localidad : number;
    localidad_nombre : string;
    madre : number;
    madre_nombre : string;
    esquema_completo : boolean;
}

export interface NinoCreate {
    cui? : string;
    nombre : string;
    apellido : string;
    sexo : string;
    fecha_nacimiento : string;
    localidad : number;
    madre : number;
}

