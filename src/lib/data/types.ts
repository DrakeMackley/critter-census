// Browser-side data model — authoritative. Spec §4.2.

export type Group = 'Bird' | 'Mammal' | 'Reptile' | 'Amphibian' | 'Fish' | 'Insect' | 'Other';
export type ConservationStatus = 'LC' | 'NT' | 'VU' | 'EN' | 'CR' | 'EW' | 'EX' | 'DD';
export type PopulationTrend = 'Decreasing' | 'Stable' | 'Increasing' | 'Unknown';

export interface Species {
  taxonId: string;
  scientificName: string;
  commonName: string;
  kingdom: 'Animalia';
  group: Group;
  conservationStatus: ConservationStatus;
  populationTrend?: PopulationTrend;
  rangeKm2?: number;
  kidFact: string;
  imageUrl: string;
  imageCredit: string;
  rangeTileSet?: string;
}

export interface Occurrence {
  taxonId: string;
  lon: number;
  lat: number;
  month: number; // 1-12
  decade: number;
}

// Sort order per spec §4.3: CR → EN → VU → NT → LC → DD.
const STATUS_ORDER: Record<ConservationStatus, number> = {
  CR: 0, EN: 1, VU: 2, NT: 3, LC: 4, DD: 5, EW: -1, EX: -2
};
const TREND_ORDER: Record<PopulationTrend, number> = {
  Decreasing: 0, Stable: 1, Increasing: 2, Unknown: 3
};

export function compareSpecies(a: Species, b: Species): number {
  const s = STATUS_ORDER[a.conservationStatus] - STATUS_ORDER[b.conservationStatus];
  if (s !== 0) return s;
  const t = TREND_ORDER[a.populationTrend ?? 'Unknown'] - TREND_ORDER[b.populationTrend ?? 'Unknown'];
  if (t !== 0) return t;
  const r = (a.rangeKm2 ?? Infinity) - (b.rangeKm2 ?? Infinity);
  if (r !== 0) return r;
  return a.commonName.localeCompare(b.commonName);
}
