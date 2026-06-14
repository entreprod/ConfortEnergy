<template>
  <v-app-bar
    app
    flat
    height="78"
    :color="scrolled ? 'rgba(250,246,240,0.92)' : 'transparent'"
    :class="['nav', { 'nav--scrolled': scrolled }]"
  >
    <router-link to="/" class="d-flex align-center">
      <v-img
        alt="Logo Confort Energy"
        contain
        :src="require('../assets/logoce2.png')"
        width="118"
        class="shrink"
      />
    </router-link>

    <v-spacer></v-spacer>

    <div class="d-none d-md-flex align-center">
      <v-btn
        v-for="link in links"
        :key="link.to"
        :to="link.to"
        text
        exact
        class="nav-link text-none mx-1"
        active-class="nav-link--active"
      >
        {{ link.label }}
      </v-btn>
      <v-btn to="/contact" depressed color="primary" class="text-none font-weight-bold ml-3 px-5" rounded>
        Devis gratuit
      </v-btn>
    </div>

    <v-menu bottom left offset-y>
      <template v-slot:activator="{ on, attrs }">
        <v-btn icon color="secondary" class="d-flex d-md-none" v-bind="attrs" v-on="on">
          <v-icon>mdi-menu</v-icon>
        </v-btn>
      </template>
      <v-list>
        <v-list-item v-for="link in links" :key="link.to" :to="link.to" exact>
          <v-list-item-title>{{ link.label }}</v-list-item-title>
        </v-list-item>
        <v-list-item to="/contact">
          <v-list-item-title class="primary--text font-weight-bold">Devis gratuit</v-list-item-title>
        </v-list-item>
      </v-list>
    </v-menu>
  </v-app-bar>
</template>

<script>
export default {
  name: 'AppBar',
  data: () => ({
    scrolled: false,
    links: [
      { label: 'Accueil', to: '/' },
      { label: 'Réalisations', to: '/realisations' },
      { label: 'Services', to: '/services' },
      { label: 'Contact', to: '/contact' },
    ],
  }),
  mounted() {
    this.onScroll();
    window.addEventListener('scroll', this.onScroll, { passive: true });
  },
  beforeDestroy() {
    window.removeEventListener('scroll', this.onScroll);
  },
  methods: {
    onScroll() {
      this.scrolled = window.scrollY > 24;
    },
  },
};
</script>

<style scoped>
.nav {
  transition: background-color 0.3s ease, box-shadow 0.3s ease;
  backdrop-filter: blur(8px);
}
.nav--scrolled {
  box-shadow: 0 4px 24px rgba(43, 39, 36, 0.07);
}
.nav-link {
  font-weight: 500;
  letter-spacing: 0.01em;
  color: #2b2724 !important;
}
.nav-link--active {
  color: #204f55 !important;
}
</style>
