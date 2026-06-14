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

        <svg class="plan-svg" viewBox="0 0 300 364" xmlns="http://www.w3.org/2000/svg" role="navigation" aria-label="Plan de navigation">
          <!-- mur extérieur (coins droits) -->
          <rect x="8" y="8" width="284" height="348" class="wall-outer" />

          <!-- cloisons (segments = ouvertures laissées libres) -->
          <g class="wall-inner">
            <!-- entrée | salon : large ouverture entre x28 et x112 -->
            <line x1="8" y1="72" x2="28" y2="72" />
            <line x1="112" y1="72" x2="132" y2="72" />
            <!-- salon | couloir (l'entrée, elle, reste ouverte sur le couloir) -->
            <line x1="132" y1="73" x2="132" y2="356" />
            <!-- couloir | cuisine (porte) puis bas de cuisine -->
            <line x1="168" y1="8" x2="168" y2="48" />
            <line x1="168" y1="82" x2="168" y2="130" />
            <!-- couloir | salle de bain : murs + porte (y160-194) -->
            <line x1="168" y1="130" x2="168" y2="160" />
            <line x1="168" y1="194" x2="168" y2="228" />
            <!-- couloir | chambre (porte) -->
            <line x1="168" y1="228" x2="168" y2="268" />
            <line x1="168" y1="302" x2="168" y2="356" />
            <!-- séparations horizontales (cuisine | sdb | chambre) -->
            <line x1="168" y1="130" x2="292" y2="130" />
            <line x1="168" y1="228" x2="292" y2="228" />
          </g>

          <!-- jambages de la grande ouverture entrée/salon -->
          <g class="jamb">
            <line x1="28" y1="72" x2="28" y2="80" />
            <line x1="112" y1="72" x2="112" y2="80" />
          </g>

          <!-- couloir (décor, non cliquable) -->
          <g class="room room--static">
            <rect class="room-fill" x="133" y="9" width="34" height="346" />
            <text class="corridor-label" x="150" y="214" text-anchor="middle" transform="rotate(-90 150 214)">couloir</text>
          </g>

          <!-- salle de bain (décor, non cliquable) -->
          <g class="room room--static">
            <rect class="room-fill" x="169" y="131" width="122" height="96" />
            <text class="sdb-glyph" x="230" y="172" text-anchor="middle">&#xF09A0;</text>
            <text class="room-sub" x="230" y="196" text-anchor="middle">salle de bain</text>
          </g>

          <!-- jonction beige : ouverture de porte couloir/sdb en beige (pas de barre blanche) -->
          <rect class="beige-bridge" x="164" y="160" width="8" height="34" />

          <!-- ACCUEIL — entrée (ouverte sur le couloir : le remplissage rejoint le couloir, sans barre blanche) -->
          <g class="room" :class="{ 'is-active': isActive('/') }" @click="go('/')">
            <rect class="room-fill" x="9" y="9" width="125" height="62" />
            <text class="room-glyph" x="70" y="31" text-anchor="middle">&#xF06A1;</text>
            <text class="nav-word" x="70" y="49" text-anchor="middle">Accueil</text>
            <text class="room-sub" x="70" y="61" text-anchor="middle">entrée</text>
          </g>

          <!-- RÉALISATIONS — salon -->
          <g class="room" :class="{ 'is-active': isActive('/realisations') }" @click="go('/realisations')">
            <rect class="room-fill" x="9" y="73" width="122" height="282" />
            <text class="room-glyph" x="70" y="196" text-anchor="middle">&#xF156D;</text>
            <text class="nav-word" x="70" y="222" text-anchor="middle">Réalisations</text>
            <text class="room-sub" x="70" y="235" text-anchor="middle">salon</text>
          </g>

          <!-- SERVICES — cuisine -->
          <g class="room" :class="{ 'is-active': isActive('/services') }" @click="go('/services')">
            <rect class="room-fill" x="169" y="9" width="122" height="120" />
            <text class="room-glyph" x="230" y="62" text-anchor="middle">&#xF0A70;</text>
            <text class="nav-word" x="230" y="88" text-anchor="middle">Services</text>
            <text class="room-sub" x="230" y="101" text-anchor="middle">cuisine</text>
          </g>

          <!-- CONTACT — chambre -->
          <g class="room" :class="{ 'is-active': isActive('/contact') }" @click="go('/contact')">
            <rect class="room-fill" x="169" y="229" width="122" height="126" />
            <text class="room-glyph" x="230" y="290" text-anchor="middle">&#xF0099;</text>
            <text class="nav-word" x="230" y="316" text-anchor="middle">Contact</text>
            <text class="room-sub" x="230" y="328" text-anchor="middle">chambre</text>
          </g>

          <!-- porte d'entrée (sur le mur extérieur, accent terracotta) -->
          <g class="entry-door">
            <line class="entry-cut" x1="18" y1="8" x2="52" y2="8" />
            <line class="entry-leaf" x1="18" y1="8" x2="18" y2="42" />
            <path class="entry-arc" d="M18,42 A34,34 0 0 0 52,8" />
          </g>

          <!-- boussole -->
          <g class="compass">
            <text x="28" y="342" text-anchor="middle" class="compass-n">N</text>
            <path d="M28,346 l-4,9 4,-3 4,3 z" />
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

/* jonction beige couloir / salle de bain */
.beige-bridge { fill: #f3ece2; }

/* porte d'entrée */
.entry-cut { stroke: #ffffff; stroke-width: 4; }
.entry-leaf { stroke: #c2724e; stroke-width: 2.4; stroke-linecap: round; }
.entry-arc { fill: none; stroke: #c2724e; stroke-width: 1.6; }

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

.room-glyph {
  font-family: 'Material Design Icons';
  font-size: 23px;
  fill: #204f55;
  transition: fill 0.25s ease;
}
.room:hover .room-glyph,
.room.is-active .room-glyph { fill: #c2724e; }
.sdb-glyph {
  font-family: 'Material Design Icons';
  font-size: 16px;
  fill: #bcb3a8;
}
.jamb line {
  stroke: #204f55;
  stroke-width: 2.4;
  stroke-linecap: round;
}

/* pièce décorative */
.room--static { cursor: default; }
.room--static .room-fill { fill: #f3ece2; }
.room--static .room-sub { fill: #b3aaa0; }
.corridor-label {
  font-family: 'Inter', sans-serif;
  font-size: 8px;
  letter-spacing: 0.22em;
  text-transform: uppercase;
  fill: #b3aaa0;
}

/* boussole */
.compass-n {
  font-family: 'Inter', sans-serif;
  font-size: 8px;
  fill: #8a8178;
}
.compass path { fill: #c2724e; }
</style>
