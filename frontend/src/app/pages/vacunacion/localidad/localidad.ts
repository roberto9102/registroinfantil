import { Component } from '@angular/core';
import { inject } from '@angular/core';
import { LocalidadService } from '../../../services/vacunacion/localidad';
import { LocalidadModel } from '../../../models/localidad';
import { signal } from '@angular/core';
import { FormsModule } from '@angular/forms';

@Component({
  imports: [FormsModule],
  selector: 'app-localidad',
  styleUrl: './localidad.css',
  templateUrl: './localidad.html',
})
export class LocalidadComponent {
  private LocalidadService = inject(LocalidadService)
  localidades = signal<LocalidadModel[]>([]);
  error = signal<string | null>(null);
  vista = signal<'listar' | 'crear' | 'actualizar' | 'eliminar'>('listar');

    mostrarLocalidades() {
        this.LocalidadService.getAll().subscribe({
        next: (data) =>{ this.localidades.set(data)},
        error: (err) => {console.error('Error al cargar vacunas:', err)
          this.error.set('Error al cargar localidades')}
    });
  }
}
