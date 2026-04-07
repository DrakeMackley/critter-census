import type { Species } from '$lib/data/types';

// Svelte 5 rune-based global state.
export const appState = $state<{
  selectedSpecies: Species | null;
  clickLngLat: [number, number] | null;
  month: number;
  climateLayerOn: boolean;
}>({
  selectedSpecies: null,
  clickLngLat: null,
  month: new Date().getMonth() + 1,
  climateLayerOn: false
});
