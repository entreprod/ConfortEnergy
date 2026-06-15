<template>
  <v-footer color="secondary" dark class="pt-12 pb-6">
    <v-container>
      <v-row>
        <v-col cols="12" md="5" class="mb-6 mb-md-0">
          <div class="display-font footer-brand">Confort Energy</div>
          <p class="footer-text mb-5" style="max-width: 320px;">
            Rénovation et décoration d'intérieur, isolation et rénovation
            énergétique. Votre confort, notre métier.
          </p>
          <div class="footer-head">Zone d'intervention</div>
          <div class="footer-text">Île-de-France &amp; alentours</div>
        </v-col>

        <v-col cols="6" sm="6" md="3">
          <div class="footer-head">Navigation</div>
          <div v-for="link in links" :key="link.to" class="mb-2">
            <router-link :to="link.to" class="footer-link">{{ link.label }}</router-link>
          </div>
        </v-col>

        <v-col cols="12" sm="6" md="4">
          <div class="footer-head">Contact</div>
          <a href="mailto:contact@confortenergy.fr" class="footer-link d-block mb-4 footer-email">
            <v-icon small color="accent" class="mr-1">mdi-email-outline</v-icon>
            contact@confortenergy.fr
          </a>
          <v-btn to="/contact" outlined small rounded class="text-none" color="white">
            Demander un devis
          </v-btn>
        </v-col>
      </v-row>

      <v-divider class="footer-divider my-6"></v-divider>
      <div class="footer-legal text-center">
        <div class="footer-copy">© {{ year }} Confort Energy</div>
        <div class="footer-credit">Développé par Entreprod</div>
      </div>
    </v-container>
  </v-footer>
</template>

<script>
export default {
  name: 'AppFooter',
  data: () => ({
    year: new Date().getFullYear(),
    links: [
      { label: 'Accueil', to: '/' },
      { label: 'Réalisations', to: '/realisations' },
      { label: 'Services', to: '/services' },
      { label: 'Contact', to: '/contact' },
    ],
  }),
};
</script>

<style scoped>
/* Marque (serif) */
.footer-brand {
  font-size: 1.5rem;
  font-weight: 700;
  margin-bottom: 14px;
}
/* En-têtes de colonnes : un seul style, partout identique */
.footer-head {
  text-transform: uppercase;
  letter-spacing: 0.16em;
  font-size: 0.72rem;
  font-weight: 600;
  color: #c2724e;
  margin-bottom: 14px;
}
/* Texte courant et liens : même taille, même famille */
.footer-text {
  color: rgba(255, 255, 255, 0.6);
  font-size: 0.95rem;
  line-height: 1.6;
}
.footer-link {
  color: rgba(255, 255, 255, 0.82) !important;
  font-size: 0.95rem;
  transition: color 0.2s ease;
}
.footer-link:hover { color: #fff !important; }
.footer-divider { border-color: rgba(255, 255, 255, 0.12) !important; }
.footer-email { word-break: break-word; }
.footer-legal { padding-top: 4px; }
.footer-copy,
.footer-credit {
  color: rgba(255, 255, 255, 0.45);
  font-size: 0.7rem;
  letter-spacing: 0.02em;
}
.footer-credit { margin-top: 3px; }
</style>
