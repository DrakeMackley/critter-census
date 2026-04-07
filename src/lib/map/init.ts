import maplibregl from 'maplibre-gl';
import 'maplibre-gl/dist/maplibre-gl.css';
import style from './style.json';

export function initMap(container: HTMLElement): maplibregl.Map {
  const map = new maplibregl.Map({
    container,
    // @ts-expect-error — MapLibre accepts a StyleSpecification object
    style,
    center: [0, 20],
    zoom: 1.8,
    minZoom: 1,
    maxZoom: 10,
    attributionControl: { compact: true }
  });

  map.addControl(new maplibregl.NavigationControl({ showCompass: false }), 'bottom-right');

  return map;
}
