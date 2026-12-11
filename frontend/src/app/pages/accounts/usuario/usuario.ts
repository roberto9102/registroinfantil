import { Component } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { inject, signal } from '@angular/core';
import { UsuarioService } from '../../../services/accounts/usuario';
import { UsuarioCreate, UsuarioModel } from '../../../models/usuario';
import { PersonalsaludService } from '../../../services/vacunacion/personalsalud';
import { MadreService } from '../../../services/vacunacion/madre';
import { Rol } from '../../../models/usuario';
import { Observable } from 'rxjs';
import { MadreModel } from '../../../models/madre';
import { PersonalsaludModel } from '../../../models/personalsalud';
import { MatCheckboxModule } from '@angular/material/checkbox';

@Component({
  standalone : true,
  imports: [FormsModule, MatCheckboxModule],
  selector: 'app-usuario',
  styleUrl: './usuario.css',
  templateUrl: './usuario.html',
})
export class UsuarioComponent {
  Rol = Rol
  private UsuarioService = inject(UsuarioService)
  private PersonalService = inject(PersonalsaludService)
  private MadreService = inject(MadreService)
  usuarios = signal<UsuarioModel[]>([]);
  madres = signal<MadreModel[]>([]);
  personales = signal<PersonalsaludModel[]>([]);
  error = signal<string | null>(null);
  vista = signal<'listar' | 'crear' | 'actualizar' | 'eliminar'>('listar');
  idSeleccionado: number | null = null;
  username = ''
  madre: number | null = null;
  personal:  number | null = null;
  is_active = true 
  rol : Rol = Rol.FAMILIAR
  password = ""

  cambiarVista(nuevaVista: 'listar' | 'crear' | 'actualizar' | 'eliminar') {
    this.error.set(null); 
    this.vista.set(nuevaVista);
    if (nuevaVista === 'listar') {
      this.mostrarUsuario()
    }
    if (nuevaVista === 'eliminar') {
      this.mostrarUsuario()
    }
    if (nuevaVista === 'crear' ) {
      this.mostrarUsuario()
      this.mostrarPersonal()
      this.mostrarMadres()
    }
      if (nuevaVista === 'actualizar' ) {
      this.mostrarUsuario()
      this.mostrarPersonal()
      this.mostrarMadres()
    }
  }

  mostrarUsuario(){
    this.UsuarioService.getAll().subscribe({
      next:(data) =>{this.usuarios.set(data)},
      error: (err) => {this.error.set(JSON.stringify(err.error))}
    })
  }

  mostrarPersonal(){
    this.PersonalService.getAll().subscribe({
      next:(data) =>{this.personales.set(data)},
      error: (err) => {this.error.set(JSON.stringify(err.error))}
    })
  }

  mostrarMadres(){
    this.MadreService.getAll().subscribe({
      next:(data) =>{this.madres.set(data)},
      error: (err) => {this.error.set(JSON.stringify(err.error))}
    })
  }

  crearUsuario(){
      const payload : UsuarioCreate = {
        username : this.username,
        password : this.password,
        is_active : true,
        rol : this.rol
      }
    if(this.madre && this.personal === null){
      payload.madre = this.madre
    } 
    if(this.personal && this.madre === null){
      payload.personal = this.personal
    } 
    this.UsuarioService.create(payload).subscribe({
      next:() =>{this.cambiarVista('listar')
        this.limpiarFormulario()
      },
      error: (err) => {this.error.set(JSON.stringify(err.error))}
    })
  }

  actualizarUsuario(){
    if(!this.idSeleccionado) return;
      const payload : Partial<UsuarioCreate> = {
      }
    if(this.username?.trim()){
      payload.username = this.username.trim()
    } 
    if(this.password?.trim()){
      payload.password = this.password.trim()
    } 
    if(this.madre && this.personal === null){
      payload.madre = this.madre
    } 
    if(this.personal && this.madre === null){
      payload.personal = this.personal
    } 
    if(this.is_active !== undefined){
      payload.is_active = this.is_active
    }
    if(this.rol !== undefined){
      payload.rol = this.rol
    }

    this.UsuarioService.update(this.idSeleccionado, payload).subscribe({
      next:() =>{this.cambiarVista('listar')
        this.limpiarFormulario()
      },
      error: (err) => {    console.log(err);
    console.log(err.error);
    this.error.set(JSON.stringify(err.error))}
    })
  }

  eliminarUsuario(){
    if(!this.idSeleccionado) return
    this.UsuarioService.delete(this.idSeleccionado).subscribe({
      next:() =>{this.cambiarVista('listar')
        this.limpiarFormulario()
      },
      error: (err) => {this.error.set(JSON.stringify(err.error))}
    })
  }

  private limpiarFormulario() {
    this.idSeleccionado = null;
    this.username = '';
    this.password = '';
    this.is_active = true;
    this.madre = 0;
    this.personal = 0
    this.rol = Rol.FAMILIAR
  }
}
