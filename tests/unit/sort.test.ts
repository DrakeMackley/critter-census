import { describe, it, expect } from 'vitest';
import { compareSpecies } from '../../src/lib/data/types';
import type { Species } from '../../src/lib/data/types';

const mk = (o: Partial<Species>): Species => ({
  taxonId: '0',
  scientificName: 'X',
  commonName: 'X',
  kingdom: 'Animalia',
  group: 'Mammal',
  conservationStatus: 'LC',
  kidFact: '',
  imageUrl: '',
  imageCredit: '',
  ...o
});

describe('compareSpecies', () => {
  it('sorts by extinction risk CR → LC', () => {
    const list = [mk({ conservationStatus: 'LC' }), mk({ conservationStatus: 'CR' }), mk({ conservationStatus: 'VU' })];
    list.sort(compareSpecies);
    expect(list.map((s) => s.conservationStatus)).toEqual(['CR', 'VU', 'LC']);
  });

  it('breaks ties by population trend (decreasing first)', () => {
    const a = mk({ commonName: 'A', conservationStatus: 'EN', populationTrend: 'Stable' });
    const b = mk({ commonName: 'B', conservationStatus: 'EN', populationTrend: 'Decreasing' });
    expect([a, b].sort(compareSpecies)[0]).toBe(b);
  });

  it('then by smaller range size', () => {
    const a = mk({ commonName: 'A', conservationStatus: 'VU', rangeKm2: 1000 });
    const b = mk({ commonName: 'B', conservationStatus: 'VU', rangeKm2: 500 });
    expect([a, b].sort(compareSpecies)[0]).toBe(b);
  });

  it('finally by common name alphabetical', () => {
    const a = mk({ commonName: 'Zebra', conservationStatus: 'LC' });
    const b = mk({ commonName: 'Antelope', conservationStatus: 'LC' });
    expect([a, b].sort(compareSpecies)[0]).toBe(b);
  });
});
