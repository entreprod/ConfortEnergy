<template>
  <v-footer color="secondary" dark class="py-8">
    <v-container>
      <v-row align="center">
        <v-col cols="12" md="6" class="text-center text-md-left">
          <div class="text-h6 font-weight-bold mb-1">Confort Energy</div>
          <div class="footer-tagline">Rénovation &amp; Isolation du bâtiment</div>
        </v-col>
        <v-col cols="12" md="6" class="text-center text-md-right">
          <v-btn
            v-for="link in links"
            :key="link.href"
            text
            small
            class="text-none footer-link"
            :href="link.href"
          >
            {{ link.label }}
          </v-btn>
        </v-col>
        <v-col cols="12">
          <v-divider class="footer-divider my-4"></v-divider>
          <div class="text-center footer-copy">
            © {{ year }} Confort Energy — Tous droits réservés
          </div>
        </v-col>
      </v-row>
    </v-container>
  </v-footer>
</template>

<script>
  export default {
    name: 'AppFooter',
    data: () => ({
      year: new Date().getFullYear(),
      links: [
        { label: 'Accueil', href: '#accueil' },
        { label: 'Services', href: '#services' },
        { label: 'Pourquoi nous', href: '#engagements' },
        { label: 'Contact', href: '#contact' },
      ],
    }),
  }
</script>

<style scoped>
  .footer-tagline { color: rgba(255, 255, 255, 0.7); }
  .footer-link { color: rgba(255, 255, 255, 0.85) !important; }
  .footer-divider { border-color: rgba(255, 255, 255, 0.15) !important; }
  .footer-copy { color: rgba(255, 255, 255, 0.6); font-size: 0.85rem; }
</style>
