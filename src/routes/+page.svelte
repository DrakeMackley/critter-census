<script lang="ts">
  import { onMount } from 'svelte';
  import { initMap } from '$lib/map/init';

  let mapEl: HTMLDivElement;

  onMount(() => {
    const map = initMap(mapEl);
    return () => map.remove();
  });
</script>

<main>
  <header class="hud">
    <h1>Critter Census</h1>
    <button type="button" class="surprise">Surprise me!</button>
  </header>
  <div bind:this={mapEl} class="map" aria-label="World map of critters"></div>
</main>

<style>
  main {
    position: fixed;
    inset: 0;
  }
  .map {
    position: absolute;
    inset: 0;
  }
  .hud {
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    z-index: 10;
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 16px 20px;
    pointer-events: none;
  }
  .hud h1 {
    font-family: var(--font-display);
    font-weight: 600;
    font-size: 28px;
    margin: 0;
    color: var(--ink);
    text-shadow: 0 1px 0 rgba(255, 255, 255, 0.6);
  }
  .surprise {
    pointer-events: auto;
    background: var(--coral);
    color: white;
    border: none;
    border-radius: 999px;
    padding: 10px 18px;
    font-family: var(--font-ui);
    font-weight: 700;
    font-size: 14px;
    cursor: pointer;
    box-shadow: 0 4px 12px rgba(31, 42, 68, 0.15);
    transition: transform var(--dur-ui) var(--ease-out-quint);
  }
  .surprise:hover {
    transform: translateY(-1px);
  }
  .surprise:focus-visible {
    outline: 3px solid var(--mustard);
    outline-offset: 2px;
  }
</style>
