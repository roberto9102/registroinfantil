import { Component } from '@angular/core';
import { RouterLink } from '@angular/router';
import { AuthService } from '../../services/accounts/auth';
import { inject } from '@angular/core';
import { Rol } from '../../models/usuario';
import { computed } from '@angular/core';

@Component({
  imports: [RouterLink],
  standalone : true,
  selector: 'app-menu',
  styleUrl: './menu.component.css',
  templateUrl: './menu.component.html',
})

export class MenuComponent {
  private auth = inject(AuthService)
    esSupervisor = computed(
    () => this.auth.perfil()?.rol === Rol.SUPERVISOR
  );
  esPersonal = computed(
    () => this.auth.perfil()?.rol === Rol.PERSONAL_SALUD
  );
  esFamiliar = computed(
    () => this.auth.perfil()?.rol === Rol.FAMILIAR
  );
}
