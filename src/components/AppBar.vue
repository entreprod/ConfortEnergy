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

    <!-- Déclencheur menu mobile -->
    <v-btn icon color="secondary" class="d-flex d-md-none" aria-label="Ouvrir le menu" @click="menu = true">
      <v-icon>mdi-menu</v-icon>
    </v-btn>

    <!-- MENU « PLAN DE MAISON » -->
    <v-dialog v-model="menu" max-width="360" content-class="plan-dialog" transition="dialog-bottom-transition">
      <div class="plan-card">
        <div class="plan-head">
          <div>
            <div class="plan-eyebrow">Confort Energy</div>
            <div class="plan-title">Trouvez votre pièce</div>
          </div>
          <v-btn icon small class="plan-close" aria-label="Fermer le menu" @click="menu = false">
            <v-icon>mdi-close</v-icon>
          </v-btn>
        </div>

        <svg class="plan-svg" viewBox="0 0 300 360" xmlns="http://www.w3.org/2000/svg" role="navigation" aria-label="Plan de navigation">
          <!-- mur extérieur -->
          <rect x="8" y="8" width="284" height="344" rx="6" class="wall-outer" />

          <!-- cloisons -->
          <g class="wall-inner">
            <line x1="8" y1="70" x2="292" y2="70" />
            <line x1="165" y1="70" x2="165" y2="240" />
            <line x1="165" y1="160" x2="292" y2="160" />
            <line x1="8" y1="240" x2="292" y2="240" />
          </g>

          <!-- portes (ouvertures + arcs) -->
          <g class="doors">
            <rect x="51" y="67" width="34" height="6" />
            <rect x="201" y="67" width="34" height="6" />
            <rect x="76" y="237" width="34" height="6" />
            <rect x="196" y="157" width="30" height="6" />
            <path d="M55,100 A30,30 0 0 1 85,70" />
            <path d="M235,100 A30,30 0 0 0 205,70" />
            <path d="M80,270 A30,30 0 0 1 110,240" />
            <path d="M200,185 A25,25 0 0 1 225,160" />
          </g>

          <!-- porte d'entrée (accent) -->
          <g class="door-main">
            <rect x="135" y="5" width="34" height="6" />
            <path d="M139,8 L139,35 M139,35 A27,27 0 0 1 166,8" />
          </g>

          <!-- pièce décorative : salle de bain (non cliquable) -->
          <g class="room room--static">
            <rect class="room-fill" x="166" y="161" width="125" height="78" />
            <text class="room-sub" x="228" y="204" text-anchor="middle">salle de bain</text>
          </g>

          <!-- ACCUEIL — entrée -->
          <g class="room" :class="{ 'is-active': isActive('/') }" @click="go('/')">
            <rect class="room-fill" x="9" y="9" width="282" height="60" />
            <path class="room-icon" d="M150,17 l-8,7 v10 h16 v-10 z M142,24 v10 M158,24 v10" />
            <text class="nav-word" x="150" y="50" text-anchor="middle">Accueil</text>
            <text class="room-sub" x="150" y="61" text-anchor="middle">entrée</text>
          </g>

          <!-- RÉALISATIONS — salon -->
          <g class="room" :class="{ 'is-active': isActive('/realisations') }" @click="go('/realisations')">
            <rect class="room-fill" x="9" y="71" width="155" height="168" />
            <path class="room-icon" d="M71,98 h30 v22 h-30 z M71,114 l9,-8 6,5 7,-7 8,8 v6 h-30 z M94,104 a3,3 0 1 0 0.1,0" />
            <text class="nav-word" x="86" y="138" text-anchor="middle">Réalisations</text>
            <text class="room-sub" x="86" y="151" text-anchor="middle">salon</text>
          </g>

          <!-- SERVICES — cuisine -->
          <g class="room" :class="{ 'is-active': isActive('/services') }" @click="go('/services')">
            <rect class="room-fill" x="166" y="71" width="125" height="88" />
            <path class="room-icon" d="M221,100 v8 M224,100 v8 M227,100 v8 M224,108 v12 M235,100 q6,4 0,15 l0,5" />
            <text class="nav-word" x="228" y="132" text-anchor="middle">Services</text>
            <text class="room-sub" x="228" y="145" text-anchor="middle">cuisine</text>
          </g>

          <!-- CONTACT — chambre -->
          <g class="room" :class="{ 'is-active': isActive('/contact') }" @click="go('/contact')">
            <rect class="room-fill" x="9" y="241" width="282" height="110" />
            <path class="room-icon" d="M92,278 h26 v17 h-26 z M92,278 l13,10 13,-10" />
            <text class="nav-word" x="105" y="312" text-anchor="middle">Contact</text>
            <text class="room-sub" x="105" y="325" text-anchor="middle">chambre</text>
          </g>

          <!-- boussole -->
          <g class="compass">
            <text x="272" y="334" text-anchor="middle" class="compass-n">N</text>
            <path d="M272,338 l-4,9 4,-3 4,3 z" />
          </g>
        </svg>
      </div>
    </v-dialog>
  </v-app-bar>
</template>

<script>
export default {
  name: 'AppBar',
  data: () => ({
    scrolled: false,
    menu: false,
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
    isActive(to) {
      return this.$route.path === to;
    },
    go(to) {
      this.menu = false;
      if (this.$route.path !== to) this.$router.push(to);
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

/* ---------- Menu plan de maison ---------- */
.plan-card {
  background: #faf6f0;
  border-radius: 22px;
  padding: 20px 20px 14px;
  box-shadow: 0 30px 70px rgba(43, 39, 36, 0.28);
}
.plan-head {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  margin-bottom: 14px;
}
.plan-eyebrow {
  font-family: 'Inter', sans-serif;
  text-transform: uppercase;
  letter-spacing: 0.18em;
  font-size: 0.64rem;
  font-weight: 600;
  color: #c2724e;
}
.plan-title {
  font-family: 'Fraunces', serif;
  font-weight: 600;
  font-size: 1.32rem;
  color: #2b2724;
  line-height: 1.1;
}
.plan-close { color: #8a8178 !important; }

.plan-svg {
  width: 100%;
  height: auto;
  display: block;
}

/* murs & cloisons */
.wall-outer {
  fill: #ffffff;
  stroke: #204f55;
  stroke-width: 3;
}
.wall-inner line {
  stroke: #204f55;
  stroke-width: 2.4;
  stroke-linecap: round;
}

/* portes */
.doors rect { fill: #ffffff; }
.doors path {
  fill: none;
  stroke: #ddd3c7;
  stroke-width: 1.1;
}
.door-main rect { fill: #faf6f0; }
.door-main path {
  fill: none;
  stroke: #c2724e;
  stroke-width: 1.6;
}

/* meubles */
.furniture rect,
.furniture circle,
.furniture line {
  fill: none;
  stroke: #e3dacf;
  stroke-width: 1.4;
}

/* pièces cliquables */
.room { cursor: pointer; }
.room-fill {
  fill: #ffffff;
  transition: fill 0.25s ease;
}
.room:hover .room-fill { fill: #f6ddd1; }
.room.is-active .room-fill { fill: #f6ddd1; }

.nav-word {
  font-family: 'Fraunces', serif;
  font-weight: 600;
  font-size: 14px;
  fill: #204f55;
  transition: fill 0.25s ease;
}
.room:hover .nav-word,
.room.is-active .nav-word { fill: #c2724e; }

.room-sub {
  font-family: 'Inter', sans-serif;
  font-style: italic;
  font-size: 9px;
  fill: #9a9189;
}

.room-icon {
  fill: none;
  stroke: #204f55;
  stroke-width: 1.5;
  stroke-linejoin: round;
  stroke-linecap: round;
  transition: stroke 0.25s ease;
}
.room:hover .room-icon,
.room.is-active .room-icon { stroke: #c2724e; }

/* pièce décorative */
.room--static { cursor: default; }
.room--static .room-fill { fill: #f3ece2; }
.room--static .room-sub { fill: #b3aaa0; }

/* boussole */
.compass-n {
  font-family: 'Inter', sans-serif;
  font-size: 8px;
  fill: #8a8178;
}
.compass path { fill: #c2724e; }
</style>
