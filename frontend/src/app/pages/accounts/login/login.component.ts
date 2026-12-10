import { Component, inject, signal } from '@angular/core';
import { FormsModule } from '@angular/forms'; 
import { AuthService } from '../../../services/accounts/auth';
import { Router } from '@angular/router';

@Component({
  imports: [FormsModule],
  selector: 'app-login',
  styleUrl: './login.component.css',
  templateUrl: './login.component.html',
})

export class LoginComponent {

  private Auth = inject(AuthService)
  private Router = inject(Router)
    username = '';
    password = '';
    mensajeError = signal<string | null > (null);

  iniciarSesion() {
  this.Auth.login(
    this.username,
    this.password
  ).subscribe({
    next: (tokens) => {
      this.Auth.guardarTokens(tokens)
      this.Auth.obtenerPerfil().subscribe({
          next: () => {
              this.Router.navigate(['/menu']);
          }
      });
    },
    error: (error) => {
      this.mensajeError.set('Credenciales incorrectas');
    }
  });
}
}
