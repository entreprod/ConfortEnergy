<template>
    <v-app-bar
      app
      color="white"
      elevation="2"
      height="72"
    >
      <div class="d-flex align-center">
        <v-img
          alt="Logo Confort Energy"
          class="shrink"
          contain
          :src="require('../assets/logoce2.png')"
          transition="scale-transition"
          width="150"
        />
      </div>

      <v-spacer></v-spacer>

      <div class="d-none d-md-flex align-center">
        <v-btn
          v-for="link in links"
          :key="link.href"
          text
          color="secondary"
          class="text-none font-weight-medium"
          :href="link.href"
        >
          {{ link.label }}
        </v-btn>
        <v-btn
          color="primary"
          depressed
          class="text-none font-weight-bold ml-2"
          href="#contact"
        >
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
          <v-list-item
            v-for="link in links"
            :key="link.href"
            :href="link.href"
          >
            <v-list-item-title>{{ link.label }}</v-list-item-title>
          </v-list-item>
          <v-list-item href="#contact">
            <v-list-item-title class="primary--text font-weight-bold">
              Devis gratuit
            </v-list-item-title>
          </v-list-item>
        </v-list>
      </v-menu>
    </v-app-bar>
</template>

<script>
  export default {
    name: 'AppBar',
    data: () => ({
      links: [
        { label: 'Accueil', href: '#accueil' },
        { label: 'Services', href: '#services' },
        { label: 'Pourquoi nous', href: '#engagements' },
        { label: 'Contact', href: '#contact' },
      ],
    }),
  }
</script>
