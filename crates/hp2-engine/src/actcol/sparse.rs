//! Index large HP1 line traces by the occupied cells of a stable collision hash.

use super::{CollisionHash, NUM_BUCKETS};

type Cell = (i32, i32, i32);

pub(super) fn large(lo: Cell, hi: Cell) -> bool {
    // A dense walk is cheaper than scanning the hash for ordinary moves.
    let span = |a: i32, b: i32| i64::from((b - a + 1).max(0));
    span(lo.0, hi.0) * span(lo.1, hi.1) * span(lo.2, hi.2) > NUM_BUCKETS as i64
}

/// The hash stores x + 256*y + 65536*z. Components can exceed 255,
/// so unpacking three bytes would lose both carries and valid aliases.
/// Enumerate just the coordinates in the trace that encode this location.
fn matching_cells(lo: Cell, hi: Cell, location: i32, mut visit: impl FnMut(Cell)) {
    let first_x = lo.0 + ((location - lo.0) & 255);
    for x in (first_x..=hi.0).step_by(256) {
        let yz = (location - x) >> 8;
        let first_y = lo.1 + ((yz - lo.1) & 255);
        for y in (first_y..=hi.1).step_by(256) {
            let z = (yz - y) >> 8;
            if (lo.2..=hi.2).contains(&z) {
                visit((x, y, z));
            }
        }
    }
}

pub(super) fn occupied_cells(
    hash: &CollisionHash,
    lo: Cell,
    hi: Cell,
    bucket: impl Fn(Cell) -> usize,
) -> Vec<Cell> {
    let mut cells = Vec::new();
    for (index, &head) in hash.head.iter().enumerate() {
        let mut cur = head;
        while cur != 0 {
            let link = hash.links[cur as usize - 1];
            if !link.actor.is_null() {
                matching_cells(lo, hi, link.i_location, |cell| {
                    if bucket(cell) == index {
                        cells.push(cell);
                    }
                });
            }
            cur = link.next;
        }
    }
    // Revisit live chains once per cell in native x, y, z order. The
    // primitive checks and prepended hit list still use the dense path.
    cells.sort_unstable();
    cells.dedup();
    cells
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::actcol::{BUCKET_MAX, Link};

    fn packed((x, y, z): Cell) -> i32 {
        x + (y << 8) + (z << 16)
    }

    #[test]
    fn packed_locations_match_dense_walk_across_carries() {
        for (lo, hi, probe) in [
            ((0, 0, 0), (512, 516, 3), (1, 2, 2)),
            ((255, 251, 252), (520, 523, 258), (511, 257, 254)),
            (
                (16255, 16250, 16381),
                (16383, 16383, 16383),
                (16383, 16383, 16383),
            ),
            ((65, 99, 5), (78, 101, 6), (3, 88, 9)),
            ((3, 4, 2), (5, 6, 7), (4, 5, 6)),
        ] {
            let location = packed(probe);
            let mut dense = Vec::new();
            for x in lo.0..=hi.0 {
                for y in lo.1..=hi.1 {
                    for z in lo.2..=hi.2 {
                        if packed((x, y, z)) == location {
                            dense.push((x, y, z));
                        }
                    }
                }
            }
            let mut indexed = Vec::new();
            matching_cells(lo, hi, location, |cell| indexed.push(cell));
            assert_eq!(indexed, dense);
        }
    }

    #[test]
    fn occupied_cells_keep_bucket_identity_and_visit_order() {
        // Three live links, including a shared cell, and an unlinked node.
        // The actor pointer is only tested for null, never dereferenced.
        let link = |cell, next| Link {
            actor: std::ptr::dangling_mut(),
            next,
            i_location: packed(cell),
        };
        let a = (4, 258, 3);
        let b = (260, 2, 4);
        let hash = CollisionHash {
            head: vec![1, 2].into_boxed_slice(),
            links: vec![link(b, 3), link(a, 0), link(b, 0), link((3, 2, 1), 0)],
            available: 4,
            actors_added: 0,
            frags_added: 0,
            used: 3,
            checks: 0,
        };
        let lo = (0, 0, 0);
        let hi = (520, 520, 6);
        let bucket = |(x, _, _): Cell| usize::from(x < 256);
        let mut dense = Vec::new();
        for x in lo.0..=hi.0 {
            for y in lo.1..=hi.1 {
                for z in lo.2..=hi.2 {
                    let cell = (x, y, z);
                    if [a, b]
                        .iter()
                        .any(|&live| bucket(cell) == bucket(live) && packed(cell) == packed(live))
                    {
                        dense.push(cell);
                    }
                }
            }
        }
        assert!(dense.len() > 2);
        assert_eq!(occupied_cells(&hash, lo, hi, bucket), dense);
        assert!(large((116, 85, 131), (12379, 2258, BUCKET_MAX)));
        assert!(!large((10, 10, 10), (11, 12, 11)));
    }
}
