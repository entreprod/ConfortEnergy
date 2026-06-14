<template>
  <v-footer color="secondary" dark class="pt-12 pb-6">
    <v-container>
      <v-row>
        <v-col cols="12" md="5" class="mb-6 mb-md-0">
          <div class="display-font text-h5 font-weight-bold mb-2">Confort Energy</div>
          <p class="footer-muted mb-4" style="max-width: 320px;">
            Rénovation et décoration d'intérieur, isolation et rénovation
            énergétique. Votre confort, notre métier.
          </p>
          <div class="eyebrow footer-muted">Zone d'intervention</div>
          <div class="footer-muted">Île-de-France &amp; alentours</div>
        </v-col>

        <v-col cols="6" sm="6" md="3">
          <div class="eyebrow mb-3" style="color: #C2724E;">Navigation</div>
          <div v-for="link in links" :key="link.to" class="mb-2">
            <router-link :to="link.to" class="footer-link">{{ link.label }}</router-link>
          </div>
        </v-col>

        <v-col cols="12" sm="6" md="4">
          <div class="eyebrow mb-3" style="color: #C2724E;">Contact</div>
          <a href="mailto:contact@confortenergy.fr" class="footer-link d-block mb-2 footer-email">
            <v-icon small color="accent" class="mr-1">mdi-email-outline</v-icon>
            contact@confortenergy.fr
          </a>
          <v-btn to="/contact" outlined small rounded class="text-none mt-2" color="white">
            Demander un devis
          </v-btn>
        </v-col>
      </v-row>

      <v-divider class="footer-divider my-6"></v-divider>
      <div class="footer-legal text-center">
        <div class="footer-copy">© {{ year }} Confort Energy — Tous droits réservés</div>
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
.footer-muted { color: rgba(255, 255, 255, 0.62); }
.footer-link {
  color: rgba(255, 255, 255, 0.85) !important;
  transition: color 0.2s ease;
}
.footer-link:hover { color: #fff !important; }
.footer-divider { border-color: rgba(255, 255, 255, 0.12) !important; }
.footer-email { word-break: break-word; }
.footer-legal { padding-top: 4px; }
.footer-copy {
  color: rgba(255, 255, 255, 0.5);
  font-size: 0.7rem;
  letter-spacing: 0.02em;
}
.footer-credit {
  color: rgba(255, 255, 255, 0.34);
  font-size: 0.62rem;
  letter-spacing: 0.04em;
  margin-top: 3px;
}
</style>
