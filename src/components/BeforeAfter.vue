<template>
  <div
    ref="root"
    class="ba"
    :style="{ aspectRatio: ratio }"
    @mousedown="startDrag"
    @touchstart="startDrag"
  >
    <img :src="after" class="ba-img" :alt="afterAlt" draggable="false" />

    <div class="ba-clip" :style="{ width: pos + '%' }">
      <img
        :src="before"
        class="ba-img ba-img-before"
        :alt="beforeAlt"
        draggable="false"
        :style="{ width: width + 'px' }"
      />
    </div>

    <span class="ba-tag ba-tag--after">Après</span>
    <span class="ba-tag ba-tag--before" :style="{ opacity: pos > 14 ? 1 : 0 }">Avant</span>

    <div class="ba-handle" :style="{ left: pos + '%' }">
      <div class="ba-line"></div>
      <div class="ba-knob">
        <v-icon size="20" color="white">mdi-arrow-left-right</v-icon>
      </div>
      <div class="ba-line"></div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'BeforeAfter',
  props: {
    before: { type: String, required: true },
    after: { type: String, required: true },
    beforeAlt: { type: String, default: 'Avant rénovation' },
    afterAlt: { type: String, default: 'Après rénovation' },
    ratio: { type: String, default: '10 / 7' },
  },
  data: () => ({ pos: 50, width: 0, dragging: false }),
  mounted() {
    this.measure();
    window.addEventListener('resize', this.measure);
    window.addEventListener('mousemove', this.onMove);
    window.addEventListener('mouseup', this.endDrag);
    window.addEventListener('touchmove', this.onMove, { passive: false });
    window.addEventListener('touchend', this.endDrag);
  },
  beforeDestroy() {
    window.removeEventListener('resize', this.measure);
    window.removeEventListener('mousemove', this.onMove);
    window.removeEventListener('mouseup', this.endDrag);
    window.removeEventListener('touchmove', this.onMove);
    window.removeEventListener('touchend', this.endDrag);
  },
  methods: {
    measure() {
      if (this.$refs.root) this.width = this.$refs.root.clientWidth;
    },
    startDrag(e) {
      this.dragging = true;
      this.onMove(e);
    },
    endDrag() {
      this.dragging = false;
    },
    onMove(e) {
      if (!this.dragging || !this.$refs.root) return;
      if (e.cancelable && e.type === 'touchmove') e.preventDefault();
      const rect = this.$refs.root.getBoundingClientRect();
      const x = (e.touches ? e.touches[0].clientX : e.clientX) - rect.left;
      this.pos = Math.max(0, Math.min(100, (x / rect.width) * 100));
    },
  },
};
</script>

<style scoped>
.ba {
  position: relative;
  width: 100%;
  overflow: hidden;
  border-radius: 18px;
  user-select: none;
  cursor: ew-resize;
  background: #efe7dc;
  box-shadow: 0 24px 60px rgba(43, 39, 36, 0.16);
}
.ba-img {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}
.ba-clip {
  position: absolute;
  inset: 0;
  width: 50%;
  overflow: hidden;
}
.ba-img-before {
  height: 100%;
  max-width: none;
  object-fit: cover;
}
.ba-tag {
  position: absolute;
  top: 16px;
  padding: 5px 14px;
  border-radius: 999px;
  font-size: 0.72rem;
  font-weight: 600;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: #fff;
  backdrop-filter: blur(4px);
  transition: opacity 0.2s ease;
}
.ba-tag--after { right: 16px; background: rgba(32, 79, 85, 0.92); }
.ba-tag--before { left: 16px; background: rgba(43, 39, 36, 0.82); }
.ba-handle {
  position: absolute;
  top: 0;
  bottom: 0;
  display: flex;
  flex-direction: column;
  align-items: center;
  transform: translateX(-50%);
}
.ba-line {
  flex: 1;
  width: 3px;
  background: #fff;
  box-shadow: 0 0 8px rgba(0, 0, 0, 0.25);
}
.ba-knob {
  width: 46px;
  height: 46px;
  border-radius: 50%;
  background: #204f55;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 6px 18px rgba(0, 0, 0, 0.3);
  border: 3px solid #fff;
}
</style>
